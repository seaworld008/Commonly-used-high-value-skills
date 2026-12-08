---
name: setup-pre-commit
description: Set up or revise Husky and lint-staged pre-commit checks in JavaScript and TypeScript repositories.
zh_description: "为 JavaScript 或 TypeScript 仓库配置 Husky 和 lint-staged 提交前检查。"
version: "1.0.0"
author: "Matt Pocock"
source: "github:mattpocock/skills"
source_url: "https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/setup-pre-commit/SKILL.md"
license: "MIT"
tags: ["git-hooks", "husky", "lint-staged"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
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

## Verify the result

- Verify the package install path and platform-specific hook execution.
- Confirm hook code and lockfile are tracked together.
- Report any checks still run only in CI and avoid automatically committing the setup.

## References

- [Reviewed upstream](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/setup-pre-commit/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Husky documentation](https://typicode.github.io/husky/)
- [lint-staged documentation](https://github.com/lint-staged/lint-staged)
