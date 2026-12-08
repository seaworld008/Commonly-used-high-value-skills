"""Run the shared-store installer against a disposable user directory."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "bin/install-skills.js"
NODE = shutil.which("node")
pytestmark = pytest.mark.skipif(not NODE, reason="Node is required")


@pytest.fixture
def host(tmp_path):
    home = tmp_path / "user"
    home.mkdir()
    source = tmp_path / "source"
    skill = source / "category/demo"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("# Released skill\n", encoding="utf-8")
    hook = tmp_path / "home.cjs"
    hook.write_text(f"require('node:os').homedir = () => {json.dumps(str(home))};\n", encoding="utf-8")

    def cli(*args):
        return subprocess.run(
            [NODE, "--require", str(hook), str(INSTALLER), "install",
             "--source-root", str(source), *args],
            cwd=tmp_path, text=True, capture_output=True,
        )

    return home, skill, cli


def write(source, text):
    source.mkdir(parents=True, exist_ok=True)
    (source / "SKILL.md").write_text(text, encoding="utf-8")


def test_default_is_one_user_copy_and_links_only_detected_clients(host):
    home, source, cli = host
    for client in (".claude", ".cursor", ".openclaw"):
        (home / client).mkdir()
    dry = cli("--dry-run")
    assert dry.returncode == 0, dry.stderr
    assert "Shared copies to write: 1." in dry.stdout
    assert not (home / ".agents").exists()
    assert not (home / ".claude/skills").exists()
    result = cli()
    assert result.returncode == 0, result.stderr
    shared = home / ".agents/skills/demo"
    assert (shared / "SKILL.md").read_bytes() == (source / "SKILL.md").read_bytes()
    for client in (".claude", ".cursor", ".openclaw"):
        linked = home / client / "skills/demo"
        assert linked != shared and linked.resolve() == shared.resolve()
        assert (linked / "SKILL.md").read_bytes() == (source / "SKILL.md").read_bytes()
    assert not (home / ".codex").exists()
    assert not (home / ".gemini").exists()
    receipt = shared.parent / ".high-value-skills-manifest.json"
    before = receipt.read_bytes()
    before_time = receipt.stat().st_mtime_ns
    repeat = cli()
    assert repeat.returncode == 0, repeat.stderr
    assert "Shared copies to write: 0." in repeat.stdout
    assert receipt.read_bytes() == before and receipt.stat().st_mtime_ns == before_time


def test_old_owned_copies_migrate_and_a_single_override_stays_active(host):
    home, source, cli = host
    codex = home / ".codex/skills"
    claude = home / ".claude/skills"
    for client, root in (("codex", codex), ("claude", claude)):
        install = cli("--target", client, "--dir", str(root))
        assert install.returncode == 0, install.stderr
    customized = claude / "demo/SKILL.md"
    customized.write_text("# Local usage notes\n", encoding="utf-8")
    write(claude / "local-extra", "# Independently installed\n")
    result = cli()
    assert result.returncode == 0, result.stderr
    mounted = home / ".agents/skills/demo/SKILL.md"
    assert mounted.read_text() == "# Local usage notes\n"
    assert customized.resolve() == mounted.resolve()
    assert not (codex / "demo").exists()
    assert (claude / "local-extra/SKILL.md").read_text() == "# Independently installed\n"
    (source / "SKILL.md").write_text("# Next release\n", encoding="utf-8")
    update = cli()
    assert update.returncode == 0, update.stderr
    assert mounted.read_text() == "# Local usage notes\n"


def test_distinct_local_variants_are_preserved_without_arbitrary_choice(host):
    home, _, cli = host
    canonical = home / ".agents/skills/demo"
    claude = home / ".claude/skills/demo"
    assert cli("--target", "claude", "--dir", str(claude.parent)).returncode == 0
    write(canonical, "# Codex custom\n")
    write(claude, "# Claude custom\n")
    result = cli()
    assert result.returncode == 0, result.stderr
    assert "Preserved conflict demo:" in result.stdout
    assert claude.resolve() != canonical.resolve()
    assert (canonical / "SKILL.md").read_text() == "# Codex custom\n"
    assert (claude / "SKILL.md").read_text() == "# Claude custom\n"


def test_shared_release_updates_are_visible_without_relinking(host):
    home, source, cli = host
    (home / ".claude").mkdir()
    assert cli().returncode == 0
    link = home / ".claude/skills/demo"
    shared = home / ".agents/skills/demo"
    before = link.lstat().st_mtime_ns
    (source / "SKILL.md").write_text("# New release\n", encoding="utf-8")
    update = cli()
    assert update.returncode == 0, update.stderr
    assert link.resolve() == shared.resolve()
    assert (link / "SKILL.md").read_text() == "# New release\n"
    assert link.lstat().st_mtime_ns == before


def test_failed_link_keeps_verified_previous_copy(host, tmp_path):
    home, _, cli = host
    claude = home / ".claude/skills"
    assert cli("--target", "claude", "--dir", str(claude)).returncode == 0
    # Inject a filesystem failure at the linking operation.
    inject = tmp_path / "fault.cjs"
    inject.write_text(
        "require('node:fs').symlinkSync = () => { throw Error('injected failure'); };\n",
        encoding="utf-8",
    )
    hook = tmp_path / "home.cjs"
    hook.write_text(hook.read_text() + f"require({json.dumps(str(inject))});\n")
    failure = cli()
    assert failure.returncode != 0 and "injected failure" in failure.stderr
    assert (claude / "demo/SKILL.md").read_text() == "# Released skill\n"
    assert (claude / "demo").resolve() == claude / "demo"


def test_foreign_variant_stays_in_its_own_client(host):
    home, source, cli = host
    claude = home / ".claude/skills/demo"
    write(claude, "# Local only\n")
    result = cli()
    assert result.returncode == 0, result.stderr
    assert "Preserved foreign entry:" in result.stdout
    assert (claude / "SKILL.md").read_text() == "# Local only\n"
    assert (home / ".agents/skills/demo/SKILL.md").read_bytes() == (source / "SKILL.md").read_bytes()


def install_fault_hook(tmp_path, code):
    hook = tmp_path / "fault.cjs"
    hook.write_text(code, encoding="utf-8")
    home_hook = tmp_path / "home.cjs"
    existing = home_hook.read_text(encoding="utf-8")
    home_hook.write_text(existing + f"require({json.dumps(str(hook))});\n", encoding="utf-8")
    return home_hook, existing


def test_edit_during_client_migration_is_restored(host, tmp_path):
    home, _, cli = host
    claude = home / ".claude/skills"
    assert cli("--target", "claude", "--dir", str(claude)).returncode == 0
    install_fault_hook(
        tmp_path,
        "const fs=require('node:fs'), path=require('node:path');\n"
        "const rename=fs.renameSync;\n"
        f"const client={json.dumps(str(claude / 'demo'))};\n"
        "fs.renameSync=(a,b)=>{\n"
        "  if (a===client && path.basename(b)==='previous') "
        "fs.writeFileSync(path.join(a,'SKILL.md'), '# Editor saved a change\\n');\n"
        "  return rename(a,b);\n"
        "};\n",
    )
    failed = cli()
    assert failed.returncode != 0 and "changed during migration" in failed.stderr
    assert (claude / "demo/SKILL.md").read_text() == "# Editor saved a change\n"
    assert (claude / "demo").resolve() == claude / "demo"
    assert not (home / ".agents/skills/.high-value-skills-shared-lock").exists()


def test_concurrent_shared_edit_is_archived_outside_lock_and_retry_succeeds(host, tmp_path):
    home, source, cli = host
    assert cli().returncode == 0
    target = home / ".agents/skills/demo/SKILL.md"
    (source / "SKILL.md").write_text("# New release\n", encoding="utf-8")
    hook, original = install_fault_hook(
        tmp_path,
        "const fs=require('node:fs');\n"
        "const copy=fs.cpSync;\n"
        f"const canonical={json.dumps(str(target))};\n"
        "fs.cpSync=(...args)=>{\n"
        "  copy(...args);\n"
        "  fs.writeFileSync(canonical, '# Concurrent local edit\\n');\n"
        "};\n",
    )
    migrated = cli()
    assert migrated.returncode == 0, migrated.stderr
    assert "Preserved concurrent shared changes" in migrated.stdout
    assert target.read_text() == "# New release\n"
    archives = list((home / ".agents/.high-value-skills-backups").rglob("SKILL.md"))
    assert [file.read_text() for file in archives] == ["# Concurrent local edit\n"]
    assert not (home / ".agents/skills/.high-value-skills-shared-lock").exists()
    hook.write_text(original, encoding="utf-8")
    (source / "SKILL.md").write_text("# Later release\n", encoding="utf-8")
    retry = cli()
    assert retry.returncode == 0, retry.stderr
    assert target.read_text() == "# Later release\n"
