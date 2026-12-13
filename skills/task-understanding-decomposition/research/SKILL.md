---
name: research
description: 'Answer a bounded research question. Use for a short technical decision note with primary sources, version checks and a clearly stated conclusion.'
zh_description: "围绕明确问题核对一手证据，生成带引用、可用于决策的 Markdown 笔记。"
version: "1.0.1"
author: "Matt Pocock"
source: "github:mattpocock/skills"
source_url: "https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/engineering/research/SKILL.md"
license: "MIT"
tags: ["research", "evidence", "documentation"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Research

## When to use

Use when the user wants a short, decision-oriented investigation supported by
first-party evidence. Identify the question, relevant product or implementation versions
and the output location if a file is requested.

## Workflow

1. Break the question into independently verifiable claims. Identify the owning source
   for each claim, such as official documentation, the source repository, a standard or
   published data.

2. Check the material facts against available primary evidence. Record versions,
   publication dates and stable references, and distinguish current guidance from
   historical behavior.

3. Compare conflicting sources. Determine whether they address different versions or
   scopes before classifying a material claim as unresolved.

4. Write the answer or note with supporting links immediately after the relevant
   paragraph or list item. Include what changes the decision and which facts require
   live confirmation.

5. Use delegated work only when the host and user permit it. Review and integrate any
   delegated evidence, and keep the research task useful when working in a single
   session.

## Choose the path

| Situation | Action |
| --- | --- |
| Official documentation | Useful for supported behavior and recommended usage. |
| Pinned source or API | Useful for precise implementation details and observed contracts. |
| Secondary source | Use as a lead, then verify material claims with the owning source. |

## Example

For a library migration decision, cite the current release notes and the implementation
contract for the installed major version. Record any feature the official docs describe
that the installed version does not expose.

```markdown
## Claim
The selected version supports the proposed configuration.

- Evidence: link to the versioned configuration reference.
- Cross-check: link to the corresponding interface definition.
- Open point: verify the same behavior in the deployed build.
```

## Resolve disagreement between sources

A release note introduces an option, the current manual documents it
and the project's pinned executable rejects it. Separate the product
claim from the question of whether the project can use it today.

| Evidence | What it can establish |
| --- | --- |
| Versioned release note | The announced scope and version of the change. |
| Project lockfile | The dependency selected for a reproducible install. |
| Actual executable and help output | The version and interface available in this environment. |

Check that the command resolves to the expected binary. If it does,
report whether the feature requires an upgrade or an alternative.
If it does not, explain the mismatch and limit the recommendation to
the verified environment. A requested note can stay in the response
unless a separate document is part of the deliverable.

## Verify the result

- Each material claim is traceable to a source.
- The note separates evidence, assumptions and unresolved points.
- Save the report in the existing repository notes structure when the user requests a
  file.

## References

- [Reviewed upstream](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/engineering/research/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [GitHub permanent links to code](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)
