---
name: setup-pre-commit
description: Configure Husky and lint-staged. Use when adding fast pre-commit checks to JavaScript or TypeScript projects or debugging partially staged commits.
zh_description: "为 JavaScript 或 TypeScript 仓库配置 Husky 和 lint-staged 提交前检查。"
version: "1.0.2"
author: "Matt Pocock"
source: "github:mattpocock/skills"
source_url: "https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/setup-pre-commit/SKILL.md"
license: "MIT"
tags: ["git-hooks", "husky", "lint-staged"]
created_at: "2026-12-08"
updated_at: "2026-12-27"
quality: 2
complexity: "intermediate"
---

# Setup Pre Commit

## When to use

Use for an explicit request to set up or adjust commit-time checks. Read the package
manager from lockfiles and inspect current scripts, hooks, formatting config and CI.

## Workflow

1. Decide which checks must run on staged paths and which belong in CI. Keep commit-time
   checks fast and deterministic while leaving full validation intact.

2. Install only required development dependencies using the chosen manager and preserve
   the lockfile. Inspect the installed Husky and lint-staged version before configuring
   them.

3. Merge hook commands into the existing hook and preserve `prepare` steps. Keep
   formatting limited to the agreed file patterns and retain existing ignore rules.

4. Handle partially staged files and paths with spaces using lint-staged's supported
   arguments rather than manual filenames assembled in shell.

5. Run the hook against a disposable checkout or a controlled staged fixture, including
   a known failing case. Verify the working-tree and index outputs before delivery.

## Choose the path

| Situation | Action |
| --- | --- |
| Formatting | Use lint-staged for selected staged paths. |
| Whole-repo typecheck | Use only if its cost and compatibility fit the commit-time budget. |
| Full suites and release gates | Keep them in CI even when hooks run locally. |

## Example

For an npm repository that already has `prepare`, preserve its original action and add
the Husky setup in the project's existing convention. Test that a staged formatting fix
leaves an unrelated unstaged edit alone.

```json
{
  "*.{js,jsx,ts,tsx,md,json}": "prettier --write"
}
```

## Verify that unstaged edits stay private

Use a disposable repository or clean fixture with the project's actual
hook configuration. Stage one line and then edit a different line in
the same file. Record both diffs before invoking the hook through the
project's supported test path.

| Fixture | Expected result |
| --- | --- |
| No matching staged paths | Skip irrelevant tools without formatting the entire project. |
| Partially staged file | Only the intended staged change and applicable formatting enter the index. |
| Filename containing spaces | The tool receives one file argument. |
| Failing checker | The commit is blocked and both sets of edits remain recoverable. |

Compare staged and unstaged diffs again after success and failure.
Check existing hook path configuration before proposing changes.
Avoid replacing a user's hooks or staging unrelated work as part of
an installation test. Never finish setup by staging the entire checkout.
Check `git diff --cached --name-only` against the intended paths, then
inspect the staged hunks. Leave pre-existing index entries untouched.

## Verify the result

- Verify the package install path and platform-specific hook execution.
- Confirm hook code and lockfile are tracked together.
- Report any checks still run only in CI and avoid automatically committing the setup.

## References

- The [upstream removal](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.changeset/remove-setup-pre-commit.md) explains why blanket staging was unsafe. This local adaptation retains the isolated verification procedure.
- [Reviewed upstream](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/setup-pre-commit/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Husky documentation](https://typicode.github.io/husky/)
- [lint-staged documentation](https://github.com/lint-staged/lint-staged)
