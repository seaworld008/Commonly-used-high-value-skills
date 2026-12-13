"""Only complete, reviewed license variants count as classification evidence."""
from pathlib import Path

import pytest

from scripts.github_artifact_provider import GitHubArtifactProvider

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(("name", "expected"), [
    ("playwright", "Apache-2.0"),
    ("cloudflare-deploy", "Apache-2.0"),
    ("notion-knowledge-capture", "MIT"),
    ("vercel-deploy", "MIT"),
    ("hermes-agent", "MIT"),
])
def test_reviewed_text_is_matched_as_a_whole(name, expected):
    folder = next((ROOT / "skills").glob(f"*/{name}"))
    license_file = "LICENSE.upstream.txt" if name == "hermes-agent" else "LICENSE.txt"
    data = (folder / license_file).read_bytes()
    detect = GitHubArtifactProvider._detect_license_spdx
    assert detect(data) == (expected,)
    assert not detect(data + b"\nRedistribution prohibited.")
    assert not detect(data[: len(data) // 2])
