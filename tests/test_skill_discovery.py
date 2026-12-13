"""Exercise the published CLI and the index it ships with, without installing skills."""
import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "bin/install-skills.js"
CATALOG = ROOT / "docs/catalog.json"


def test_catalog_matches_every_canonical_trigger():
    rows = json.loads(CATALOG.read_text(encoding="utf-8"))["skills"]
    paths = sorted(ROOT.glob("skills/*/*/SKILL.md"))
    assert len({row["name"] for row in rows}) == len(rows) == len(paths)
    assert "docs/catalog.json" in json.loads((ROOT / "package.json").read_text())["files"]
    for row, path in zip(rows, paths):
        assert row["path"] == path.relative_to(ROOT).as_posix()
        fm = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
        for key in ("description", "zh_description", "tags", "name", "version"):
            assert row[key] == fm[key], (path, key)
        assert row["explicit_invocation"] is (fm.get("disable-model-invocation") is True)


def cli(tmp_path, *args):
    if not shutil.which("node"):
        pytest.skip("requires Node.js")
    return subprocess.run(
        ["node", str(CLI), *args], cwd=tmp_path, capture_output=True, encoding="utf-8",
        env={**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path)},
    )


@pytest.mark.parametrize(("query", "first"), [
    ("Prisma Postgres", "prisma-postgres-setup"),
    ("Ｐｌａｙｗｒｉｇｈｔ", "playwright"),
    ("动态字体", "ios-design"),
    ("Azure KQL", "azure-kusto"),
    ("prisma-database-setup", "prisma-database-setup"),
])
def test_bilingual_search(tmp_path, query, first):
    result = cli(tmp_path, "search", query, "--json")
    assert result.returncode == 0, result.stderr
    hits = json.loads(result.stdout)
    assert hits[0]["name"] == first
    assert not any(tmp_path.iterdir())


def test_search_boundaries(tmp_path):
    result = cli(tmp_path, "search", "azure", "--category", "devops-sre", "--json")
    hits = json.loads(result.stdout)
    assert hits and all(hit["category"] == "devops-sre" for hit in hits)
    assert json.loads(cli(tmp_path, "search", "azure unknownword123456", "--json").stdout) == []
    assert "explicit" in cli(tmp_path, "search", "grill-me").stdout.lower()
    for args in (("search",), ("search", "   "), ("search", ".*"), ("search", "pdf", "--source-root", ".")):
        assert cli(tmp_path, *args).returncode != 0
    assert not any(tmp_path.iterdir())


def test_every_exact_name_is_first_and_no_install_is_needed(tmp_path):
    if not shutil.which("node"):
        pytest.skip("requires Node.js")
    script = """
    const { searchSkills } = require(process.argv[1]);
    const { skills } = require(process.argv[2]);
    for (const row of skills) {
      if (searchSkills(skills, row.name)[0]?.name !== row.name) {
        throw new Error(row.name);
      }
    }
    """
    subprocess.run(["node", "-e", script, str(CLI.with_name("search-skills.js")), str(CATALOG)],
                   check=True, cwd=tmp_path)
    assert not any(tmp_path.iterdir())


def test_selection_corpus_checks_search_only(tmp_path):
    # Model selection uses the prompts separately. This checks only the catalog query.
    cases = json.loads((ROOT / "evals/cross-agent/skill-selection.json").read_text(encoding="utf-8"))
    names = {row["name"] for row in json.loads(CATALOG.read_text(encoding="utf-8"))["skills"]}
    assert len({case["query"] for case in cases}) == len(cases) >= 25
    for case in cases:
        assert case["prompt"].strip()
        assert case["expected"] != case["avoid"] and case["avoid"] in names
        result = cli(tmp_path, "search", case["query"], "--json")
        assert result.returncode == 0, result.stderr
        matches = json.loads(result.stdout)
        assert matches and matches[0]["name"] == case["expected"], case
