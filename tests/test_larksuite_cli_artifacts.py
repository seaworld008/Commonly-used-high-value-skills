import hashlib
import json
import stat
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def canonical_files(root: Path) -> list[Path]:
    """Match source inventory semantics after local Python compilation."""
    return [
        path
        for path in root.rglob("*")
        if path.is_file()
        and "__pycache__" not in path.relative_to(root).parts
        and path.suffix not in {".pyc", ".pyo"}
    ]


def test_canonical_files_ignore_bytecode_but_not_unmanaged_source(tmp_path):
    (tmp_path / "SKILL.md").write_text("# Skill\n")
    (tmp_path / "extra.txt").write_text("Must remain visible to inventory checks.\n")
    (tmp_path / "module.pyc").write_bytes(b"bytecode-fixture")
    cache = tmp_path / "__pycache__"
    cache.mkdir()
    (cache / "module.cpython-313.pyc").write_bytes(b"bytecode-fixture")
    assert {path.name for path in canonical_files(tmp_path)} == {"SKILL.md", "extra.txt"}


MAPPING_PATH = REPO_ROOT / "docs/sources/larksuite-cli-2026-05.skills.json"
REVIEWED_COMMIT = "c5fbf1a52df77d5cb9cac2b1501770b2fb9af7d2"
NOVEMBER_17_REVIEWED_COMMIT = "3d82c85419ad7560ad017db7a3972a596b5fbeb1"
SEPTEMBER_30_REVIEWED_COMMIT = "7beffb086d7fa3c5b843d8affa7c089f49cfc65e"
SEPTEMBER_14_REVIEWED_COMMIT = "39aaf9fca0e08825b51f6d8c6c617bf781db761b"
SEPTEMBER_6_REVIEWED_COMMIT = "7fd6ef3c07182257ce776cdc5a614e122d5bd4b3"
AUGUST_31_REVIEWED_COMMIT = "6646386e0996b1ff5df640bccff834a20bcb203b"
AUGUST_24_REVIEWED_COMMIT = "56ad837c3d8f4c49d6b9725a3530c37408533ead"
PREVIOUS_REVIEWED_COMMIT = "ca35f6061616d4f47681368bbbef03be28193dc9"
INITIAL_REVIEWED_COMMIT = "755daa4de3ea12785c43a15244ffb8f012122c13"
EXPECTED_COUNTS = {'lark-approval': 18,
 'lark-attendance': 2,
 'lark-base': 34,
 'lark-calendar': 16,
 'lark-contact': 5,
 'lark-doc': 45,
 'lark-drive': 62,
 'lark-event': 10,
 'lark-im': 62,
 'lark-mail': 37,
 'lark-markdown': 7,
 'lark-okr': 28,
 'lark-openapi-explorer': 2,
 'lark-shared': 8,
 'lark-sheets': 33,
 'lark-skill-maker': 2,
 'lark-slides': 51,
 'lark-task': 20,
 'lark-whiteboard': 32,
 'lark-wiki': 15,
 'lark-workflow-meeting-summary': 2,
 'lark-workflow-standup-report': 2,
 'lark-meeting': 31}

EXPECTED_PATH_COMMITS = {'lark-approval': '0d5334a0cdfdf18b0313ba051befb2848493ecda',
 'lark-attendance': '69ae326d01a9163ca22408c746e052003cf0af2c',
 'lark-base': '9067ec079bfa0b1ae2266cd91d1c1ee4a1ce824d',
 'lark-calendar': '7bd7708fae3eb8c637e9cc1221ca310a2ab77cb2',
 'lark-contact': '87be09ef5f227c7b63d5eba40649544b5bec0133',
 'lark-doc': '97f0dabe7b046f45cfd820453b8305aeed47a601',
 'lark-drive': 'a3e6b9ef362e689a0af0a8aeedf4d4381012a0ef',
 'lark-event': 'ecfe7f3f5af7bf844af858e52c21386eb68fee46',
 'lark-im': '341ee384fd668a963a68382cb48f73b8143879be',
 'lark-mail': 'd1ae4727324533f30b12c866f47f25a03f21f56d',
 'lark-markdown': 'd1ae4727324533f30b12c866f47f25a03f21f56d',
 'lark-okr': '3d82c85419ad7560ad017db7a3972a596b5fbeb1',
 'lark-openapi-explorer': '83dfb068ad8bb4052787d80ca415118a20849b85',
 'lark-shared': '74991aa69d997506a196bb8fa514f435b4e9aa60',
 'lark-sheets': 'd5a32489b93050c88a21e54784593dd3effd452b',
 'lark-skill-maker': '83dfb068ad8bb4052787d80ca415118a20849b85',
 'lark-slides': '017b19a793ad71794a02887ede04757f3d82e10d',
 'lark-task': 'daeed8575c9393f7ed633f39e69a6b47c60fa658',
 'lark-whiteboard': '27ab8fbea3e6f2b07e93a26bc635e0e52023d7a0',
 'lark-wiki': 'd1ae4727324533f30b12c866f47f25a03f21f56d',
 'lark-workflow-meeting-summary': 'e525beb8d6ddecbde68ea3b2df292f1d70a66fa5',
 'lark-workflow-standup-report': '049ddf771b435e86a4f5a71e616336ec44341160',
 'lark-meeting': '05e9c6ef74290f78601892ed9eb8a6389d8fc8ca'}

LOCAL_OVERLAYS = {
    "lark-approval": {
        "skills/knowledge-and-pm-integrations/lark-approval/"
        "references/lark-approval-instance-form-control-parameters.md",
    },
    "lark-mail": {
        "skills/knowledge-and-pm-integrations/lark-mail/"
        "references/lark-mail-html.md",
    },
    "lark-meeting": {
        "skills/knowledge-and-pm-integrations/lark-meeting/"
        "references/vc-domain-boundaries.md",
    },
    "lark-okr": {
        "skills/knowledge-and-pm-integrations/lark-okr/"
        "references/lark-okr-indicator-update.md",
        "skills/knowledge-and-pm-integrations/lark-okr/"
        "references/lark-okr-indicators.md",
        "skills/knowledge-and-pm-integrations/lark-okr/"
        "references/lark-okr-progress-list.md",
    },
    "lark-slides": {
        "skills/knowledge-and-pm-integrations/lark-slides/"
        "references/visual-planning.md",
    },
}
LOCAL_OVERLAY_DATES = {"lark-meeting": "2026-08-24"}


def _mode(path: Path) -> str:
    return "100755" if stat.S_IMODE(path.stat().st_mode) & 0o111 else "100644"


def test_lark_complete_directory_mirrors_are_exact_and_owned() -> None:
    mapping = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))
    entries = {entry["normalized_slug"]: entry for entry in mapping["skills"]}
    assert set(entries) == set(EXPECTED_COUNTS)

    for slug, expected_count in EXPECTED_COUNTS.items():
        entry = entries[slug]
        origin = entry["origins"][0]
        content_artifacts = [a for a in origin["artifacts"] if a["source"] != "LICENSE"]
        license_artifacts = [a for a in origin["artifacts"] if a["source"] == "LICENSE"]
        if license_artifacts:
            expected_target = str(Path(entry["repo_skill"]).parent / "LICENSE.upstream.txt")
            assert license_artifacts == [{"source": "LICENSE", "target": expected_target, "type": "file"}]
            assert hashlib.sha256((REPO_ROOT / expected_target).read_bytes()).hexdigest() == origin["tracking"]["license_checkpoint"]["content_sha256"]
        source_root = f"skills/{slug}"
        target_root = f"skills/knowledge-and-pm-integrations/{slug}"
        canonical_root = REPO_ROOT / target_root

        assert entry["kind"] == (
            "overlay" if slug in LOCAL_OVERLAYS or slug == "lark-sheets" else "mirror"
        )
        assert entry["sync_mode"] == "monitor"
        assert len(entry["origins"]) == (
            2 if slug in LOCAL_OVERLAYS or slug == "lark-sheets" else 1
        )
        assert origin["path"] == (source_root + "/SKILL.md" if slug in {"lark-sheets", "lark-doc", "lark-skill-maker"} else source_root)
        assert origin["sync_mode"] == "monitor"
        if slug in LOCAL_OVERLAYS:
            local_targets = LOCAL_OVERLAYS[slug]
            claimed_targets = {
                artifact["target"] for artifact in content_artifacts
            }
            assert local_targets.isdisjoint(claimed_targets)
            assert len(claimed_targets) == expected_count - len(local_targets) - len(license_artifacts)
            local_origin = entry["origins"][1]
            assert local_origin == {
                "repo": "local-repo/curation",
                "path": target_root,
                "license": None,
                "sync_mode": "local-only",
                "artifacts": [
                    {
                        "source": local_target,
                        "target": local_target,
                        "type": "file",
                    }
                    for local_target in sorted(local_targets)
                ],
                "tracking": {
                    "channel": "local",
                    "ref": "local",
                    "resolved_commit": None,
                    "path_commit": None,
                    "content_sha256": None,
                    "last_checked_at": LOCAL_OVERLAY_DATES.get(
                        slug, "2026-08-20"
                    ),
                    "last_synced_at": LOCAL_OVERLAY_DATES.get(
                        slug, "2026-08-20"
                    ),
                },
            }
        elif slug == "lark-sheets":
            archived = entry["origins"][1]
            assert archived["sync_mode"] == "archived"
            assert archived["tracking"]["ref"] == SEPTEMBER_14_REVIEWED_COMMIT
            assert {Path(a["target"]).name for a in archived["artifacts"]} == {
                "sheets_df.py", "lark-sheets-legacy-command-migration.md",
            }
            assert len(content_artifacts) == expected_count - 2 - len(license_artifacts)
            assert all(a["type"] == "file" for a in content_artifacts)
        elif slug in {"lark-doc", "lark-skill-maker"}:
            expected_content = [{
                "source": source_root + "/SKILL.md",
                "target": target_root + "/SKILL.md",
                "type": "file",
            }]
            if slug == "lark-doc":
                expected_content.append({
                    "source": source_root + "/references",
                    "target": target_root + "/references",
                    "type": "directory",
                })
            assert content_artifacts == expected_content
        else:
            assert content_artifacts == [
                {
                    "source": source_root,
                    "target": target_root,
                    "type": "directory",
                }
            ]
        assert origin["tracking"]["channel"] == "default_branch"
        assert origin["tracking"]["ref"] == "main"
        assert entry["upstream"]["last_synced_commit"] == REVIEWED_COMMIT
        assert entry["upstream"]["path_commit"] == EXPECTED_PATH_COMMITS[slug]
        assert origin["tracking"]["resolved_commit"] == REVIEWED_COMMIT
        assert origin["tracking"]["path_commit"] == EXPECTED_PATH_COMMITS[slug]

        actual = {
            path.relative_to(REPO_ROOT).as_posix(): path
            for path in canonical_files(canonical_root)
        }
        managed = {item["path"]: item for item in entry["managed_files"]}
        assert len(actual) == expected_count
        assert set(actual) == set(managed)
        for repo_path, path in actual.items():
            record = managed[repo_path]
            assert record["owner"] == slug
            assert record["mode"] == _mode(path)
            assert record["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()


def test_lark_license_lineage_is_locked_to_reviewed_commit() -> None:
    mapping = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))
    expected = {
        "path": "LICENSE",
        "blob_sha": "2b8bbb5e9c46b1abc3a5ac68ee190baf046ba968",
        "content_sha256": (
            "c969fc7e3af68e6bf40b0d8dd9c3dcc377eb685a2139535b203b39fdcad739ee"
        ),
        "spdx": "MIT",
        "resolved_commit": REVIEWED_COMMIT,
        "api_spdx": "MIT",
    }
    for entry in mapping["skills"]:
        assert entry["origins"][0]["tracking"]["license_checkpoint"] == expected


def test_live_sync_loader_accepts_current_artifact_ownership() -> None:
    from scripts.sync_upstream import load_skills_with_upstream
    errors = [(entry["name"], entry["load_error"])
              for entry in load_skills_with_upstream() if entry.get("load_error")]
    assert errors == [], "Offline validators and the actual sync loader must agree"


def test_lark_whitespace_adaptations_are_scoped_and_clean() -> None:
    adapted = {
        "skills/knowledge-and-pm-integrations/lark-calendar/SKILL.md",
        *{
            path
            for paths in LOCAL_OVERLAYS.values()
            for path in paths
        },
    }
    for repo_path in adapted:
        lines = (REPO_ROOT / repo_path).read_text(encoding="utf-8").splitlines()
        assert all(line == line.rstrip() for line in lines)

    mapping = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))
    attempts = mapping["verification_attempts"]
    assert len(attempts) >= 10
    assert attempts[8]["target"] == "larksuite/cli@017b19a793ad71794a02887ede04757f3d82e10d"
    assert attempts[0]["target"] == (
        f"larksuite/cli@{INITIAL_REVIEWED_COMMIT}"
    )
    assert "whitespace-only" in attempts[0]["evidence"]
    assert attempts[1]["target"] == (
        "larksuite/cli@"
        f"{INITIAL_REVIEWED_COMMIT}.."
        f"{PREVIOUS_REVIEWED_COMMIT}"
    )
    assert "outside the 25 declared artifact sets" in attempts[1]["evidence"]
    assert attempts[2]["target"] == (
        f"larksuite/cli@{PREVIOUS_REVIEWED_COMMIT}..{AUGUST_24_REVIEWED_COMMIT}"
    )
    assert "Merged lark-minutes, lark-vc, and lark-vc-agent" in (
        attempts[2]["evidence"]
    )
    assert attempts[3]["target"] == f"larksuite/cli@{AUGUST_24_REVIEWED_COMMIT}"
    assert "Explicit reviewer checkpoint" in attempts[3]["evidence"]
    assert attempts[4]["target"] == f"larksuite/cli@{AUGUST_31_REVIEWED_COMMIT}"
    assert "Explicit reviewer checkpoint" in attempts[4]["evidence"]
    assert attempts[5]["target"] == (
        f"larksuite/cli@{SEPTEMBER_6_REVIEWED_COMMIT}"
    )
    assert attempts[5]["result"] == "success"
    assert attempts[6]["target"] == f"larksuite/cli@{SEPTEMBER_14_REVIEWED_COMMIT}"
    assert attempts[6]["result"] == "success"
    assert attempts[7]["target"] == f"larksuite/cli@{SEPTEMBER_30_REVIEWED_COMMIT}"
    assert "complete declared artifact sets" in attempts[7]["evidence"]
    assert attempts[9]["target"] == f"larksuite/cli@{NOVEMBER_17_REVIEWED_COMMIT}"
    assert attempts[9]["result"] == "success"


def test_lark_latest_review_has_explicit_evidence():
    mapping = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))
    latest = mapping["verification_attempts"][-1]
    assert latest["target"] == f"larksuite/cli@{REVIEWED_COMMIT}"
    assert latest["date"] == "2026-11-29"
    assert latest["result"] == "success"
    assert "Explicit reviewer checkpoint" in latest["evidence"]
