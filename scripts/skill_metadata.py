"""Shared read-only metadata for discovery, tags and portfolio analysis."""
from __future__ import annotations

import re

import yaml


def parse_frontmatter(text: str) -> dict:
    match = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not match:
        return {}
    fields = yaml.safe_load(match.group(1))
    if not isinstance(fields, dict):
        raise ValueError("Expected a YAML mapping in skill frontmatter")
    return fields


def parse_tags(value: list | str) -> list[str]:
    # Older entries quoted the whole YAML sequence as a single string.
    if isinstance(value, str):
        value = yaml.safe_load(value) if value.strip().startswith("[") else value.split(",")
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError("Expected a list of skill tags")
    return [item.strip() for item in value if item.strip()]
