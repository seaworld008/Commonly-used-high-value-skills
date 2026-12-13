---
name: reddit-automation
description: 'Draft Reddit replies for human review. Use when researching relevant community threads, checking posting rules or preparing transparent responses with affiliation disclosed.'
zh_description: "查找相关 Reddit 讨论，起草有帮助且披露关联关系的回复供人工审核。"
version: "1.0.1"
author: "doany.ai"
source: "github:flowkit-labs/skills"
source_url: "https://github.com/flowkit-labs/skills/blob/90c852bee7aaf90a914b0ac066264a12690ed8ac/reddit-automation/SKILL.md"
license: "MIT"
tags: ["reddit", "community", "drafting"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Reddit Automation

## When to use

Use for finding conversations where firsthand expertise can help and preparing drafts
for review. Work with public threads or an authorized integration and respect each
community's rules.

## Workflow

1. Write down the problem the product actually solves and the expertise the user can
   truthfully provide. Search related communities using the problem's language rather
   than only brand terms.

2. Read the original thread, subreddit rules and recent responses. Drop locked, stale,
   resolved or self-promotion-prohibited threads and conversations where the product is
   unrelated.

3. Rank candidates by question specificity, timing, fit and ability to give a concrete
   answer. Keep the exact URL, date, subreddit and the evidence for why a response would
   add value.

4. Lead with a useful answer that works even if the reader never visits a link. Disclose
   the actual affiliation when mentioning the product and ground claims in facts
   supplied by the user.

5. Return a short list of draft replies for human review. Keep posting, account actions
   and scheduled outreach outside the drafting workflow.

## Choose the path

| Situation | Action |
| --- | --- |
| Direct advice request | Answer with steps the reader can use immediately. |
| Competitor mention | Avoid unsupported comparisons and disparagement. |
| Rules or disclosure unclear | Leave the thread out until the community policy is clear. |

## Example

For a thread about cleaning repeated rows in a spreadsheet, explain how to choose a
deduplication key and preserve a backup. Mention a tool only when its documented
behavior materially solves the issue.

```text
Thread: <public link and date>
Fit: the author specifically asked how to deduplicate orders.
Draft: Choose the order ID as the key. Export a backup, then compare row totals.
Disclosure if a tool is mentioned: I work on <tool>.
Review: confirm the community permits that mention.
```

## Decide whether a thread deserves a reply

Read the original question, accepted solutions and community rules before
drafting. Check whether the author wants troubleshooting, a comparison
or direct experience. A matching keyword alone gives little evidence of
intent.

| Thread context | Drafting decision |
| --- | --- |
| Existing answer resolves the issue | Skip unless a verifiable correction would materially help. |
| Community prohibits promotion | Avoid promotional drafts and respect restrictions on participation. |
| User asks for a reproducible example | Offer a small example and disclose relevant affiliations. |
| A claim requires personal experience | Omit it unless the user supplied that experience. |

For each retained draft include the thread link, the unanswered point
and the basis for any factual claim. Remove tracking parameters and
unnecessary product links. Leave account actions to the account owner.

## Verify the result

- Verify each link and rule before recommending a draft.
- Use claims the user can substantiate, with a natural disclosure where relevant.
- Avoid bulk replies, duplicate copy, private messages and invented personal experience.

## References

- [Reviewed upstream](https://github.com/flowkit-labs/skills/blob/90c852bee7aaf90a914b0ac066264a12690ed8ac/reddit-automation/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Reddit rules](https://redditinc.com/policies/reddit-rules)
