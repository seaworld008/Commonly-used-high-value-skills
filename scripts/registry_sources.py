"""Match a skills.sh directory entry to its advertised GitHub coordinates.

This verifies structure, not publisher identity, licensing or code safety.
"""
from __future__ import annotations

import re

_DIRECTORY_URL = re.compile(
    r"https://skills\.sh/([A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100})/"
    r"([A-Za-z0-9_][A-Za-z0-9_.-]{0,199})"
)


def directory_repo(candidate: dict) -> str | None:
    match = _DIRECTORY_URL.fullmatch(str(candidate.get("url", "")))
    if not match:
        return None
    repo, slug = match.groups()
    if repo.split("/")[1] in {".", ".."} or slug != candidate.get("name"):
        return None
    if candidate.get("source") != f"skills.sh ({repo})":
        return None
    return repo
