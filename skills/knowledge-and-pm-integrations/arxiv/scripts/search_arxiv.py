#!/usr/bin/env python3
"""Search arXiv and display results in a clean format.

Usage:
    python search_arxiv.py "GRPO reinforcement learning"
    python search_arxiv.py "GRPO reinforcement learning" --max 10
    python search_arxiv.py "GRPO reinforcement learning" --sort date
    python search_arxiv.py --author "Yann LeCun" --max 5
    python search_arxiv.py --category cs.AI --sort date --max 10
    python search_arxiv.py --id 2402.03300
    python search_arxiv.py --id 2402.03300,2401.12345 --metadata
"""
import argparse
import json
import re
import sys
import urllib.request
import urllib.parse
from defusedxml import ElementTree as ET

MAX_FEED_BYTES = 8 * 1024 * 1024

NS = {'a': 'http://www.w3.org/2005/Atom'}

def search(query=None, author=None, category=None, ids=None, max_results=None, sort="relevance", metadata=False):
    params = {}

    requested = [value.strip() for value in ids.split(',')] if ids is not None else []
    if requested:
        if not all(requested):
            raise ValueError("Empty arXiv ID")
        params['id_list'] = ','.join(requested)
    else:
        parts = []
        if query:
            parts.append(f'all:{query}')
        if author:
            parts.append(f'au:{author}')
        if category:
            parts.append(f'cat:{category}')
        if not parts:
            print("Error: provide a query, --author, --category, or --id")
            sys.exit(1)
        params['search_query'] = ' AND '.join(parts)

    if max_results is None:
        max_results = len(requested) or 5
    if max_results < 1:
        raise ValueError("--max must be positive")
    params['max_results'] = str(max_results)

    sort_map = {"relevance": "relevance", "date": "submittedDate", "updated": "lastUpdatedDate"}
    params['sortBy'] = sort_map.get(sort, sort)
    params['sortOrder'] = 'descending'

    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(params)

    req = urllib.request.Request(url, headers={'User-Agent': 'HermesAgent/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = resp.read(MAX_FEED_BYTES + 1)
    if len(data) > MAX_FEED_BYTES:
        raise ValueError("arXiv feed exceeds 8 MiB. Narrow the query or lower --max.")

    root = ET.fromstring(data, forbid_dtd=True)
    if root.tag != f"{{{NS['a']}}}feed":
        raise ValueError("Expected an arXiv Atom feed")
    entries = root.findall('a:entry', NS)

    if metadata:
        found = set()
        for entry in entries:
            url = urllib.parse.urlsplit(entry.findtext("a:id", "", NS).strip())
            paper = url.path.removeprefix("/abs/")
            title = " ".join(entry.findtext("a:title", "", NS).split())
            author = entry.findtext("a:author/a:name", "", NS).strip()
            date = entry.findtext("a:published", "", NS)[:10]
            if (url.hostname != "arxiv.org" or not url.path.startswith("/abs/")
                    or not re.fullmatch(r"(?:[0-9]{4}\.[0-9]{4,5}|[A-Za-z.-]+/[0-9]{7})(?:v[0-9]+)?", paper)
                    or not title or not author or not date):
                raise ValueError("Invalid or incomplete arXiv metadata entry")
            found.update((paper, re.sub(r"v[0-9]+$", "", paper)))
            print(json.dumps({"id": paper, "title": title, "first_author": author,
                              "published": date}, ensure_ascii=False))
        missing = [value for value in requested if value not in found]
        if missing:
            raise ValueError("Missing arXiv IDs: " + ", ".join(missing))
        return

    if not entries:
        print("No results found.")
        return

    total = root.find('{http://a9.com/-/spec/opensearch/1.1/}totalResults')
    if total is not None:
        print(f"Found {total.text} results (showing {len(entries)})\n")

    for i, entry in enumerate(entries):
        title = entry.find('a:title', NS).text.strip().replace('\n', ' ')
        raw_id = entry.find('a:id', NS).text.strip()
        full_id = raw_id.split('/abs/')[-1] if '/abs/' in raw_id else raw_id
        published = entry.find('a:published', NS).text[:10]
        updated = entry.find('a:updated', NS).text[:10]
        authors = ', '.join(a.find('a:name', NS).text for a in entry.findall('a:author', NS))
        summary = entry.find('a:summary', NS).text.strip().replace('\n', ' ')
        cats = ', '.join(c.get('term') for c in entry.findall('a:category', NS))

        print(f"{i+1}. {title}")
        print(f"   ID: {full_id} | Published: {published} | Updated: {updated}")
        print(f"   Authors: {authors}")
        print(f"   Categories: {cats}")
        print(f"   Abstract: {summary[:300]}{'...' if len(summary) > 300 else ''}")
        print(f"   Links: https://arxiv.org/abs/{full_id} | https://arxiv.org/pdf/{full_id}")
        print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("words", nargs="*")
    parser.add_argument("--max", type=int, dest="max_results")
    parser.add_argument("--sort", choices=["relevance", "date", "updated"], default="relevance")
    parser.add_argument("--author")
    parser.add_argument("--category")
    parser.add_argument("--id", dest="ids")
    parser.add_argument("--metadata", action="store_true", help="Emit one JSON object per paper")
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)
    args = vars(parser.parse_intermixed_args())
    args["query"] = " ".join(args.pop("words"))
    try:
        search(**args)
    except ValueError as exc:
        parser.error(str(exc))
