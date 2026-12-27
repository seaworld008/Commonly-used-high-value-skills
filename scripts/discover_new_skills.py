#!/usr/bin/env python3
"""Discover new agent skills from external sources.

Scans GitHub, skills.sh, and ClawHub for popular agent skills,
compares against locally indexed skills, and reports new discoveries.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from threading import Lock
from email.utils import parsedate_to_datetime
from time import sleep, time

try:
    from provenance_v2 import atomic_write_json
except ModuleNotFoundError:  # pragma: no cover - package-style unit import
    from scripts.provenance_v2 import atomic_write_json

try:
    from registry_sources import directory_repo
except ModuleNotFoundError:  # package-style import
    from scripts.registry_sources import directory_repo

REPO_ROOT = Path(__file__).resolve().parents[1]

WATCHED_REPOS = [
    "alirezarezvani/claude-skills",
    "obra/superpowers",
    "anthropics/skills",
    "ComposioHQ/awesome-claude-skills",
]

SEARCH_QUERIES = [
    "SKILL.md agent skill in:path language:Markdown stars:>10",
    "claude code skill SKILL.md stars:>5",
]

SEARCH_KEYWORDS = [
    "kubernetes",
    "docker",
    "terraform",
    "aws",
    "react",
    "nextjs",
    "python",
    "rust",
    "typescript",
    "testing",
    "security",
    "devops",
    "database",
    "api",
    "performance",
    "debugging",
    "automation",
    "documentation",
    "code review",
    "refactoring",
    "supabase",
    "tailwind",
    "graphql",
    "web scraping",
    "data analysis",
]

SOURCE_GITHUB = "github"
SOURCE_SKILLS_SH = "skills_sh"
SOURCE_CLAWHUB = "clawhub"
SOURCE_HEALTH_LOCK = Lock()
# GitHub search allows about 10 code-search requests per minute.
RATE_LIMIT_RETRIES = 2
RATE_LIMIT_DEFAULT_DELAY = 30.0
RATE_LIMIT_MAX_DELAY = 65.0
# Total seconds one run may spend waiting, so retries cannot exhaust the job timeout.
RATE_LIMIT_WAIT_BUDGET = 900.0
_rate_limit_waited = 0.0


def utc_now() -> datetime:
    return datetime.now(UTC)


def utc_day() -> str:
    return utc_now().strftime("%Y-%m-%d")


def utc_timestamp() -> str:
    return utc_now().strftime("%Y-%m-%dT%H:%M:%SZ")


def resolve_github_token() -> str | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token
    try:
        result = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (FileNotFoundError, subprocess.SubprocessError, TimeoutError):
        return None
    candidate = result.stdout.strip()
    if result.returncode == 0 and candidate:
        return candidate
    return None


def get_local_skill_names(skills_dir: Path) -> set[str]:
    names = set()
    if not skills_dir.exists():
        return names
    for skill_md in skills_dir.glob("*/*/SKILL.md"):
        names.add(skill_md.parent.name)
    return names


def load_rejected_keys(path: Path) -> tuple[set[str], set[str]]:
    """Return (rejected_names, rejected_urls) from the persistent rejection cache.

    The rejection cache lets maintainers record "we already looked at this and
    decided not to add it" so weekly discovery runs don't keep re-proposing it.
    Missing file is treated as empty cache.
    """
    names: set[str] = set()
    urls: set[str] = set()
    if not path.exists():
        return names, urls
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return names, urls
    for entry in data.get("rejected", []) or []:
        if not isinstance(entry, dict):
            continue
        name = entry.get("name") or entry.get("key")
        url = entry.get("url")
        if name:
            names.add(name.strip())
        if url:
            urls.add(url.strip())
    return names, urls


def load_retired_skill_names(path: Path) -> set[str]:
    """Load hard-retirement denylist names from the portfolio policy."""
    if not path.exists():
        return set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return set()
    names: set[str] = set()
    for entry in data.get("retired_skills", []) or []:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get("name", "")).strip()
        if name:
            names.add(name)
    return names


def new_source_health() -> dict[str, dict]:
    return {
        SOURCE_GITHUB: {"status": "unknown", "queries": 0, "results": 0, "errors": []},
        SOURCE_SKILLS_SH: {"status": "unknown", "queries": 0, "results": 0, "errors": []},
        SOURCE_CLAWHUB: {"status": "unknown", "queries": 0, "results": 0, "errors": []},
    }


def classify_fetch_error(status_code: int | None, message: str) -> dict[str, str | int | None]:
    lowered = message.lower()
    if status_code == 401:
        kind = "unauthorized"
    elif status_code == 403 and "rate limit" in lowered:
        kind = "rate_limited"
    elif status_code == 403:
        kind = "forbidden"
    elif status_code == 404:
        kind = "not_found"
    elif status_code == 429:
        kind = "rate_limited"
    elif status_code is None:
        kind = "network_error"
    elif 500 <= status_code <= 599:
        kind = "upstream_error"
    else:
        kind = "request_failed"
    return {"kind": kind, "status_code": status_code, "message": message}


def record_query(source_health: dict[str, dict], source_key: str) -> None:
    with SOURCE_HEALTH_LOCK:
        source_health[source_key]["queries"] += 1


def record_results(source_health: dict[str, dict], source_key: str, count: int) -> None:
    with SOURCE_HEALTH_LOCK:
        source_health[source_key]["results"] += count


def record_error(
    source_health: dict[str, dict],
    source_key: str,
    *,
    status_code: int | None,
    message: str,
) -> None:
    with SOURCE_HEALTH_LOCK:
        source_health[source_key]["errors"].append(classify_fetch_error(status_code, message))


def finalize_source_health(source_health: dict[str, dict]) -> dict[str, dict]:
    finalized: dict[str, dict] = {}
    for source_key, raw in source_health.items():
        entry = {
            "queries": raw["queries"],
            "results": raw["results"],
            "raw_results": raw["results"],
            "emitted": 0,
            "unique_emitted": 0,
            "errors": sorted(
                raw["errors"],
                key=lambda item: (
                    str(item.get("kind", "")),
                    str(item.get("status_code", "")),
                    str(item.get("message", "")),
                ),
            ),
            "status": "unknown",
        }
        if raw["queries"] == 0:
            entry["status"] = "unknown"
        elif not raw["errors"]:
            entry["status"] = "healthy"
        elif raw["results"] > 0:
            entry["status"] = "degraded"
        else:
            entry["status"] = "unavailable"
        finalized[source_key] = entry
    return finalized


def flatten_errors(source_health: dict[str, dict]) -> list[dict]:
    errors = []
    for source_key in (SOURCE_GITHUB, SOURCE_SKILLS_SH, SOURCE_CLAWHUB):
        entry = source_health[source_key]
        for item in entry.get("errors", []):
            error = dict(item)
            error["source"] = source_key
            errors.append(error)
    return errors


def parse_http_date(value: str) -> float | None:
    try:
        parsed = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if parsed.tzinfo is None:
        # HTTP dates without a zone (asctime format) are GMT.
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.timestamp()


def rate_limit_delay(exc: urllib.error.HTTPError) -> float | None:
    """Return the wait before retrying a rate-limited response, or None if it is not one."""
    headers = exc.headers
    retry_after = headers.get("Retry-After") if headers else None
    remaining = headers.get("X-RateLimit-Remaining") if headers else None
    if exc.code != 429 and not (exc.code == 403 and (retry_after or remaining == "0")):
        return None
    delay = RATE_LIMIT_DEFAULT_DELAY
    reset = headers.get("X-RateLimit-Reset") if headers else None
    if retry_after and retry_after.strip().isdigit():
        delay = float(retry_after)
    elif retry_after and (retry_at := parse_http_date(retry_after)) is not None:
        delay = retry_at - time()
    elif reset and reset.strip().isdigit():
        delay = float(reset) - time()
    return min(max(delay, 1.0), RATE_LIMIT_MAX_DELAY)


def reserve_rate_limit_wait(delay: float) -> bool:
    global _rate_limit_waited
    with SOURCE_HEALTH_LOCK:
        if _rate_limit_waited + delay > RATE_LIMIT_WAIT_BUDGET:
            return False
        _rate_limit_waited += delay
        return True


def fetch_url(
    url: str,
    *,
    source_key: str,
    source_health: dict[str, dict],
    headers: dict | None = None,
    retries: int = 1,
    rate_limit_retries: int = RATE_LIMIT_RETRIES,
) -> str | None:
    request_headers = {"User-Agent": "skills-discovery-bot"}
    if headers:
        request_headers.update(headers)

    record_query(source_health, source_key)
    req = urllib.request.Request(url, headers=request_headers)
    last_exc: Exception | None = None
    attempt = 0
    rate_limit_attempt = 0
    while attempt <= retries:
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            delay = rate_limit_delay(exc)
            if (
                delay is not None
                and rate_limit_attempt < rate_limit_retries
                and reserve_rate_limit_wait(delay)
            ):
                rate_limit_attempt += 1
                print(f"  Rate limited by {url}; retrying in {delay:.0f}s", file=sys.stderr)
                sleep(delay)
                continue
            record_error(source_health, source_key, status_code=exc.code, message=str(exc))
            print(f"  Warning: Request failed for {url}: {exc}", file=sys.stderr)
            return None
        except urllib.error.URLError as exc:
            last_exc = exc
        except Exception as exc:  # pragma: no cover
            last_exc = exc

        if attempt < retries:
            sleep(0.5 * (attempt + 1))
        attempt += 1

    message = str(last_exc) if last_exc else "unknown error"
    record_error(source_health, source_key, status_code=None, message=message)
    print(f"  Warning: Request failed for {url}: {message}", file=sys.stderr)
    return None


def github_api_get(url: str, token: str | None, source_health: dict[str, dict]) -> dict | list | None:
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "skills-discovery-bot",
    }
    if token:
        headers["Authorization"] = f"token {token}"

    content = fetch_url(url, source_key=SOURCE_GITHUB, source_health=source_health, headers=headers)
    if not content:
        return None
    try:
        return json.loads(content)
    except json.JSONDecodeError as exc:
        record_error(source_health, SOURCE_GITHUB, status_code=None, message=f"json_decode_error: {exc}")
        return None


def make_discovery(
    *,
    source_key: str,
    name: str,
    source: str,
    url: str,
    repo_stars: int,
    description: str,
) -> dict:
    normalized_stars = (
        repo_stars
        if type(repo_stars) is int and repo_stars >= 0
        else 0
    )
    return {
        "source_key": source_key,
        "name": str(name or "").strip(),
        "source": str(source or "").strip(),
        "url": str(url or "").strip(),
        "repo_stars": normalized_stars,
        "description": str(description or ""),
        "discovered_at": utc_day(),
    }


def discover_from_watched_repos(token: str | None, source_health: dict[str, dict]) -> list[dict]:
    discoveries = []
    for repo in WATCHED_REPOS:
        print(f"  Checking watched repo: {repo}")
        info = github_api_get(f"https://api.github.com/repos/{repo}", token, source_health)
        if not isinstance(info, dict):
            continue

        # Pin the commit before enumerating its tree. The importer resolves
        # /commits/{ref}, so a tree object ID cannot be used in blob links.
        branch = info.get("default_branch")
        if not isinstance(branch, str) or not branch:
            record_error(source_health, SOURCE_GITHUB, status_code=None,
                         message=f"missing default branch for {repo}")
            continue
        base = f"https://api.github.com/repos/{repo}"
        commit = github_api_get(
            f"{base}/commits/{urllib.parse.quote(branch, safe='')}", token, source_health
        )
        if not isinstance(commit, dict):
            continue
        commit_sha = commit.get("sha")
        if not isinstance(commit_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", commit_sha):
            record_error(source_health, SOURCE_GITHUB, status_code=None,
                         message=f"invalid default branch commit for {repo}")
            continue
        tree = github_api_get(
            f"{base}/git/trees/{commit_sha}?recursive=1", token, source_health
        )
        if not isinstance(tree, dict):
            continue
        if tree.get("truncated") or not isinstance(tree.get("tree"), list):
            record_error(source_health, SOURCE_GITHUB, status_code=None,
                         message=f"incomplete Git tree for {repo}")
            continue
        items = [
            item for item in tree["tree"]
            if item.get("type") == "blob" and item.get("mode") in {"100644", "100755"}
            and item.get("path", "").endswith("/SKILL.md")
        ]
        record_results(source_health, SOURCE_GITHUB, len(items))
        for item in items:
            path = item["path"]
            parts = Path(path).parts
            if len(parts) >= 2 and parts[-1] == "SKILL.md":
                discoveries.append(
                    make_discovery(
                        source_key=SOURCE_GITHUB,
                        name=parts[-2],
                        source=f"GitHub ({repo})",
                        url=f"https://github.com/{repo}/blob/{commit_sha}/{urllib.parse.quote(path)}",
                        repo_stars=info.get("stargazers_count", 0),
                        description=info.get("description", ""),
                    )
                )
    return discoveries


def discover_from_github_search(token: str | None, source_health: dict[str, dict]) -> list[dict]:
    discoveries = []
    seen_repos = set()

    for query in SEARCH_QUERIES:
        print(f"  GitHub searching: {query}")
        encoded_q = urllib.parse.quote(query)
        url = f"https://api.github.com/search/repositories?q={encoded_q}&sort=stars&per_page=20"
        results = github_api_get(url, token, source_health)
        if not isinstance(results, dict):
            continue

        items = results.get("items", [])
        record_results(source_health, SOURCE_GITHUB, len(items))
        for repo in items:
            full_name = repo["full_name"]
            if full_name in seen_repos or full_name in WATCHED_REPOS:
                continue
            seen_repos.add(full_name)
            discoveries.append(
                make_discovery(
                    source_key=SOURCE_GITHUB,
                    name=f"[repo] {full_name}",
                    source="GitHub Search",
                    url=repo.get("html_url", ""),
                    repo_stars=repo.get("stargazers_count", 0),
                    description=repo.get("description", ""),
                )
            )
    return discoveries


def discover_from_skills_sh(keywords: list[str], source_health: dict[str, dict]) -> list[dict]:
    discoveries = []
    seen_ids = set()

    for kw in keywords:
        print(f"  skills.sh searching: {kw}")
        api_url = f"https://skills.sh/api/search?q={urllib.parse.quote(kw)}"
        content = fetch_url(api_url, source_key=SOURCE_SKILLS_SH, source_health=source_health)
        if content:
            try:
                data = json.loads(content)
                items = data.get("skills", [])
                record_results(source_health, SOURCE_SKILLS_SH, len(items))
                for item in items:
                    skill_id = item.get("id")
                    if skill_id and skill_id not in seen_ids:
                        seen_ids.add(skill_id)
                        discoveries.append(
                            make_discovery(
                                source_key=SOURCE_SKILLS_SH,
                                name=item.get("name", ""),
                                source=f"skills.sh ({item.get('source', '')})",
                                url=f"https://skills.sh/{item.get('id', '')}",
                                repo_stars=item.get("installs", 0),
                                description=f"Installs: {item.get('installs', 0)}",
                            )
                        )
                continue
            except json.JSONDecodeError as exc:
                record_error(
                    source_health,
                    SOURCE_SKILLS_SH,
                    status_code=None,
                    message=f"json_decode_error: {exc}",
                )

        page_url = f"https://skills.sh/s/{urllib.parse.quote(kw)}"
        html = fetch_url(page_url, source_key=SOURCE_SKILLS_SH, source_health=source_health)
        if not html:
            continue

        count = 0
        matches = re.finditer(
            r'href="/([^"]+/[^"]+/[^"]+)"[^>]*>.*?<strong>(.*?)</strong>.*?(\d+\.?\d*[Kk]?)',
            html,
            re.DOTALL,
        )
        for match in matches:
            skill_id = match.group(1)
            if skill_id in seen_ids:
                continue
            seen_ids.add(skill_id)
            installs_str = match.group(3).lower()
            installs = 0
            if "k" in installs_str:
                try:
                    installs = int(float(installs_str.replace("k", "")) * 1000)
                except ValueError:
                    installs = 0
            else:
                try:
                    installs = int(installs_str)
                except ValueError:
                    installs = 0
            discoveries.append(
                make_discovery(
                    source_key=SOURCE_SKILLS_SH,
                    name=match.group(2).strip(),
                    source=f"skills.sh ({skill_id.rpartition('/')[0]})",
                    url=f"https://skills.sh/{skill_id}",
                    repo_stars=installs,
                    description=f"Installs: {match.group(3)}",
                )
            )
            count += 1
        record_results(source_health, SOURCE_SKILLS_SH, count)

    return discoveries


def discover_from_clawhub(keywords: list[str], source_health: dict[str, dict]) -> list[dict]:
    discoveries = []
    seen_slugs = set()

    for kw in keywords:
        print(f"  ClawHub searching: {kw}")
        api_url = f"https://clawhub.com/api/search?q={urllib.parse.quote(kw)}"
        content = fetch_url(api_url, source_key=SOURCE_CLAWHUB, source_health=source_health)
        if content:
            try:
                data = json.loads(content)
                results = data if isinstance(data, list) else data.get("results", [])
                record_results(source_health, SOURCE_CLAWHUB, len(results))
                for item in results:
                    slug = item.get("slug")
                    if slug and slug not in seen_slugs:
                        seen_slugs.add(slug)
                        discoveries.append(
                            make_discovery(
                                source_key=SOURCE_CLAWHUB,
                                name=item.get("displayName", slug),
                                source="ClawHub",
                                url=f"https://clawhub.com/s/{slug}",
                                repo_stars=int(item.get("score", 0) * 10),
                                description=item.get("summary", ""),
                            )
                        )
                continue
            except (json.JSONDecodeError, TypeError) as exc:
                record_error(source_health, SOURCE_CLAWHUB, status_code=None, message=f"json_decode_error: {exc}")

        page_url = f"https://clawhub.com/search?q={urllib.parse.quote(kw)}"
        html = fetch_url(page_url, source_key=SOURCE_CLAWHUB, source_health=source_health)
        if not html:
            continue

        count = 0
        matches = re.finditer(r'href="/s/([^"]+)"[^>]*>.*?<h[^>]*>(.*?)</h', html, re.DOTALL)
        for match in matches:
            slug = match.group(1)
            if slug in seen_slugs:
                continue
            seen_slugs.add(slug)
            discoveries.append(
                make_discovery(
                    source_key=SOURCE_CLAWHUB,
                    name=match.group(2).strip(),
                    source="ClawHub (scraped)",
                    url=f"https://clawhub.com/s/{slug}",
                    repo_stars=0,
                    description="",
                )
            )
            count += 1
        record_results(source_health, SOURCE_CLAWHUB, count)

    return discoveries


def dedupe_discoveries(
    all_discoveries: list[dict],
    local_names: set[str],
    rejected_names: set[str] | None = None,
    rejected_urls: set[str] | None = None,
) -> list[dict]:
    rejected_names = rejected_names or set()
    rejected_urls = rejected_urls or set()
    local_keys = {name.strip().casefold() for name in local_names}
    rejected_keys = {
        name.strip().casefold() for name in rejected_names
    }
    seen_names = set()
    unique_discoveries = []
    for item in all_discoveries:
        name = str(item.get("name") or "").strip()
        url = item.get("url", "")
        source_key = item.get("source_key")
        if (
            not name
            or source_key not in {
                SOURCE_GITHUB,
                SOURCE_SKILLS_SH,
                SOURCE_CLAWHUB,
            }
            or not isinstance(url, str)
            or not url.startswith("https://")
        ):
            continue
        # Reject ambiguous registry coordinates before reserving a name.
        if source_key == SOURCE_SKILLS_SH and not directory_repo(item):
            continue
        name_key = name.casefold()
        if name_key in local_keys or name_key in seen_names:
            continue
        if name_key in rejected_keys or (url and url in rejected_urls):
            continue
        seen_names.add(name_key)
        unique_discoveries.append(item)
    unique_discoveries.sort(key=lambda entry: entry.get("repo_stars", 0), reverse=True)
    return unique_discoveries


def build_discovery_report(
    *,
    local_skill_count: int,
    all_discoveries: list[dict],
    unique_discoveries: list[dict],
    source_health: dict[str, dict],
) -> dict:
    expected_sources = {SOURCE_GITHUB, SOURCE_SKILLS_SH, SOURCE_CLAWHUB}
    if set(source_health) != expected_sources:
        raise ValueError(
            "source_health must contain github, skills_sh, and clawhub"
        )
    finalized_health = finalize_source_health(source_health)
    for item in all_discoveries:
        source_key = item.get("source_key")
        if source_key not in expected_sources:
            raise ValueError("every raw discovery requires a valid source_key")
        finalized_health[source_key]["emitted"] += 1
    for item in unique_discoveries:
        source_key = item.get("source_key")
        if source_key not in expected_sources:
            raise ValueError("every emitted discovery requires a valid source_key")
        finalized_health[source_key]["unique_emitted"] += 1
    for source_key, health in finalized_health.items():
        if health["emitted"] > health["raw_results"]:
            raise ValueError(
                f"{source_key} emitted count exceeds raw results"
            )
    return {
        "generated_at": utc_timestamp(),
        "local_skill_count": local_skill_count,
        "raw_discovered": sum(
            entry["raw_results"] for entry in finalized_health.values()
        ),
        "total_discovered": len(all_discoveries),
        "unique_discovered": len(unique_discoveries),
        "discoveries": unique_discoveries,
        "source_health": finalized_health,
        "errors": flatten_errors(finalized_health),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Discover new agent skills from external sources.")
    parser.add_argument("--output", default="docs/sources/reports/discovery.json")
    parser.add_argument("--skills-dir", default="skills")
    parser.add_argument("--keywords", help="Comma-separated list of custom keywords to search")
    parser.add_argument("--recommend", action="store_true", help="Output a recommendation Markdown table")
    parser.add_argument(
        "--rejected-file",
        default="docs/sources/rejected-candidates.json",
        help="Path to persistent rejection cache (names/URLs to skip).",
    )
    parser.add_argument(
        "--portfolio-policy",
        default="docs/sources/portfolio-policy.json",
        help="Path to permanent retired-skill policy.",
    )
    args = parser.parse_args()

    skills_dir = REPO_ROOT / args.skills_dir
    output_path = REPO_ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)

    token = resolve_github_token()
    local_names = get_local_skill_names(skills_dir)
    rejected_names, rejected_urls = load_rejected_keys(REPO_ROOT / args.rejected_file)
    retired_names = load_retired_skill_names(REPO_ROOT / args.portfolio_policy)
    rejected_names.update(retired_names)
    print(f"Local skills indexed: {len(local_names)}")
    if rejected_names or rejected_urls:
        print(f"Rejection cache: {len(rejected_names)} names, {len(rejected_urls)} URLs")

    keywords = SEARCH_KEYWORDS
    if args.keywords:
        keywords = [item.strip() for item in args.keywords.split(",") if item.strip()]

    source_health = new_source_health()
    all_discoveries: list[dict] = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        print("\n--- Checking watched repositories ---")
        watched_future = executor.submit(discover_from_watched_repos, token, source_health)

        print("\n--- Searching GitHub ---")
        github_future = executor.submit(discover_from_github_search, token, source_health)

        print("\n--- Searching skills.sh ---")
        skills_future = executor.submit(discover_from_skills_sh, keywords, source_health)

        print("\n--- Searching ClawHub ---")
        clawhub_future = executor.submit(discover_from_clawhub, keywords, source_health)

        all_discoveries.extend(watched_future.result())
        all_discoveries.extend(github_future.result())
        all_discoveries.extend(skills_future.result())
        all_discoveries.extend(clawhub_future.result())

    unique_discoveries = dedupe_discoveries(
        all_discoveries, local_names, rejected_names, rejected_urls
    )
    report = build_discovery_report(
        local_skill_count=len(local_names),
        all_discoveries=all_discoveries,
        unique_discoveries=unique_discoveries,
        source_health=source_health,
    )

    atomic_write_json(output_path, report)
    print(f"\nWrote discovery report: {output_path}")
    print(f"Total discovered: {len(all_discoveries)}, Unique/New: {len(unique_discoveries)}")

    if args.recommend:
        print("\n### Recommended New Skills (Top 20)")
        print("| Skill | Source | Stars/Installs | Description |")
        print("| :--- | :--- | :--- | :--- |")
        for item in unique_discoveries[:20]:
            name = item["name"]
            url = item["url"]
            source = item["source"]
            stars = item["repo_stars"]
            desc = item["description"].replace("\n", " ")[:100]
            if len(item["description"]) > 100:
                desc += "..."
            print(f"| [{name}]({url}) | {source} | {stars} | {desc} |")


if __name__ == "__main__":
    main()
