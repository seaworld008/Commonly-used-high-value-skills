#!/usr/bin/env python3
"""Bootstrap or refresh the repository skill provenance mapping.

The mapping should preserve existing externally tracked provenance while only
backfilling truly local-only skills as `in_house`.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import stat
from copy import deepcopy
from datetime import date
from pathlib import Path

try:
    from provenance_v2 import atomic_write_json, migrate_payload
except ModuleNotFoundError:  # pragma: no cover - import path used by unit tests
    from scripts.provenance_v2 import atomic_write_json, migrate_payload


CANONICAL_NOTE = "In-house canonical skill (local repository source of truth)."
PLACEHOLDER_REPO_URL = "https://github.com/your-org/Commonly-used-high-value-skills"


def parse_frontmatter_name(skill_md: Path) -> str:
    text = skill_md.read_text(encoding="utf-8")
    m = re.search(r"^name:\s*['\"]?([^'\"\n]+)['\"]?\s*$", text, re.MULTILINE)
    if not m:
        raise ValueError(f"Missing frontmatter name in {skill_md}")
    return m.group(1).strip()


def load_existing_payload(path: Path) -> dict | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def load_externally_mapped_repo_skills(root: Path, target_mapping: Path | None = None) -> set[str]:
    """Return repo_skill paths already claimed by non-in-house mapping files."""
    claimed: set[str] = set()
    for mapping in sorted((root / "docs/sources").glob("*.skills.json")):
        if target_mapping is not None and mapping.resolve() == target_mapping.resolve():
            continue
        data = json.loads(mapping.read_text(encoding="utf-8"))
        for item in data.get("skills", []):
            repo_skill = item.get("repo_skill")
            status = item.get("status")
            if repo_skill and status in {"verified_in_repo", "in_house"}:
                claimed.add(str(repo_skill))
    return claimed


def build_default_entry(name: str, rel: str, repo_url: str, today: str) -> dict:
    return {
        "video_name": name,
        "normalized_slug": name,
        "status": "in_house",
        "repo_skill": rel,
        "source": repo_url,
        "notes": CANONICAL_NOTE,
        "upstream": {
            "repo": "local-repo/in-house",
            "path": rel.rsplit("/", 1)[0],
            "ref": "main",
            "last_checked_at": today,
            "last_synced_at": today,
            "last_synced_commit": None,
        },
    }


def merge_existing_entry(existing: dict, *, name: str, rel: str, repo_url: str, today: str) -> dict:
    merged = deepcopy(existing)
    merged["video_name"] = name
    merged["repo_skill"] = rel

    status = merged.get("status") or "in_house"
    if status in {"verified_in_repo", "in_house"} or merged.get("normalized_slug") in (None, ""):
        merged["normalized_slug"] = name

    if status == "in_house":
        merged["source"] = repo_url
    elif not merged.get("source"):
        merged["source"] = repo_url
    if not merged.get("notes"):
        merged["notes"] = CANONICAL_NOTE

    upstream = deepcopy(merged.get("upstream") or {})
    if status == "in_house":
        upstream["repo"] = "local-repo/in-house"
        upstream["path"] = rel.rsplit("/", 1)[0]
        upstream["ref"] = "main"
        upstream["last_checked_at"] = today
        upstream.setdefault("last_synced_at", today)
        upstream.setdefault("last_synced_commit", None)
    else:
        upstream.setdefault("path", rel.rsplit("/", 1)[0])
        upstream.setdefault("ref", "main")
    if upstream:
        merged["upstream"] = upstream

    return merged


def build_official_references(existing_payload: dict | None, repo_url: str) -> list[dict]:
    references: list[dict] = []
    seen_urls: set[str] = set()
    if existing_payload:
        for item in existing_payload.get("official_references", []):
            if not isinstance(item, dict):
                continue
            url = item.get("url")
            if url == PLACEHOLDER_REPO_URL:
                continue
            if url and url not in seen_urls:
                references.append(item)
                seen_urls.add(url)

    if repo_url not in seen_urls:
        references.append(
            {
                "name": "Repository canonical skills tree",
                "url": repo_url,
                "purpose": "Marks local source-of-truth skills as in_house.",
            }
        )
    return references


def build_verification_attempts(
    *,
    existing_payload: dict | None,
    today: str,
    skill_count: int,
) -> list[dict]:
    attempts = []
    seen_attempts: set[str] = set()
    if existing_payload:
        for item in existing_payload.get("verification_attempts", []):
            if isinstance(item, dict):
                key = json.dumps(item, sort_keys=True, ensure_ascii=False)
                if key not in seen_attempts:
                    attempts.append(item)
                    seen_attempts.add(key)
    current_attempt = {
        "date": today,
        "method": "local-scan",
        "target": "skills/*/*/SKILL.md",
        "result": "success",
        "evidence": f"Merged provenance for {skill_count} local skills",
    }
    current_key = json.dumps(current_attempt, sort_keys=True, ensure_ascii=False)
    if current_key not in seen_attempts:
        attempts.append(current_attempt)
    return attempts


def without_check_dates(entry: dict) -> dict:
    """Compare provenance facts without treating a fresh scan as a content edit."""
    value = deepcopy(entry)
    value.get("upstream", {}).pop("last_checked_at", None)
    for origin in value.get("origins", []):
        origin.get("tracking", {}).pop("last_checked_at", None)
    return value


def build_in_house_mapping(
    *,
    repo_root: Path,
    repo_url: str,
    target_mapping: Path | None = None,
    existing_payload: dict | None = None,
    today: str | None = None,
    record_check: bool = False,
) -> dict:
    today = today or date.today().isoformat()
    skill_files = sorted(repo_root.glob("skills/*/*/SKILL.md"))
    externally_mapped = load_externally_mapped_repo_skills(repo_root, target_mapping)

    existing_by_path: dict[str, dict] = {}
    existing_by_name: dict[str, dict] = {}
    if existing_payload:
        for entry in existing_payload.get("skills", []):
            if not isinstance(entry, dict):
                continue
            repo_skill = entry.get("repo_skill")
            video_name = entry.get("video_name")
            if repo_skill:
                existing_by_path[repo_skill] = entry
            if video_name:
                existing_by_name[video_name] = entry

    skills = []
    for sf in skill_files:
        name = parse_frontmatter_name(sf)
        rel = sf.relative_to(repo_root).as_posix()
        if rel in externally_mapped:
            continue
        existing = existing_by_path.get(rel) or existing_by_name.get(name)
        if existing:
            skills.append(
                merge_existing_entry(
                    existing,
                    name=name,
                    rel=rel,
                    repo_url=repo_url,
                    today=today,
                )
            )
        else:
            skills.append(build_default_entry(name, rel, repo_url, today))

    skills.sort(key=lambda item: item["video_name"])

    video = {
        "url": repo_url,
        "checked_at": today,
        "note": "Auto-generated provenance mapping for all local skills.",
    }
    if existing_payload and isinstance(existing_payload.get("video"), dict):
        video.update({k: v for k, v in existing_payload["video"].items() if k != "checked_at"})
        video["url"] = repo_url
        video["checked_at"] = today

    payload = {
        "video": video,
        "official_references": build_official_references(existing_payload, repo_url),
        "skills": skills,
        "verification_attempts": build_verification_attempts(
            existing_payload=existing_payload,
            today=today,
            skill_count=len(skills),
        ),
    }
    migrated = migrate_payload(payload, repo_root, local_tracking_date=today)
    if existing_payload and not record_check:
        # Generators must be reproducible across dates. Only check timestamps are
        # ignored: hashes, modes, artifacts, licenses, and sync checkpoints must
        # still reflect real changes, never be hidden by an old snapshot.
        for entry in migrated["skills"]:
            previous = existing_by_path.get(entry.get("repo_skill"))
            if previous and without_check_dates(entry) == without_check_dates(previous):
                entry.clear()
                entry.update(deepcopy(previous))
        comparable = deepcopy(migrated)
        old_comparable = deepcopy(existing_payload)
        for value in (comparable, old_comparable):
            value.pop("verification_attempts", None)
            value.get("video", {}).pop("checked_at", None)
        if comparable == old_comparable:
            migrated["video"]["checked_at"] = existing_payload.get("video", {}).get("checked_at")
            migrated["verification_attempts"] = deepcopy(existing_payload.get("verification_attempts", []))
    return migrated


def _read_regular_utf8_no_symlink(path: Path) -> str | None:
    """Read regular UTF-8 file using O_NOFOLLOW so symlinks always hit atomic_write_json."""
    if path.is_symlink() or path.parent.is_symlink():
        return None
    dir_flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
    file_flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    try:
        dir_fd = os.open(path.parent, dir_flags)
    except OSError:
        return None
    try:
        fd = os.open(path.name, file_flags, dir_fd=dir_fd)
    except OSError:
        os.close(dir_fd)
        return None
    os.close(dir_fd)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            return None
        with os.fdopen(fd, "r", encoding="utf-8") as handle:
            fd = -1
            return handle.read()
    finally:
        if fd >= 0:
            os.close(fd)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-check", action="store_true", help="Record a fresh local scan even when source facts are unchanged")
    parser.add_argument("--write-json", default="docs/sources/in-house.skills.json")
    parser.add_argument(
        "--repo-url",
        default="https://github.com/seaworld008/Commonly-used-high-value-skills",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    out = root / args.write_json
    payload = build_in_house_mapping(
        repo_root=root,
        repo_url=args.repo_url,
        target_mapping=out,
        existing_payload=load_existing_payload(out),
        record_check=args.record_check,
    )

    out.parent.mkdir(parents=True, exist_ok=True)
    existing_text = _read_regular_utf8_no_symlink(out)
    rendered_text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    if existing_text != rendered_text:
        atomic_write_json(out, payload)
    print(f"Wrote in-house mapping: {out.relative_to(root)}")
    print(f"Skills mapped: {len(payload['skills'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
