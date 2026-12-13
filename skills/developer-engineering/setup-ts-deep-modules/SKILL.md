---
name: setup-ts-deep-modules
description: Enforce TypeScript module boundaries. Use when explicitly asked to configure dependency-cruiser rules for public exports and forbidden deep imports.
zh_description: "用公共入口和 dependency-cruiser 检查约束 TypeScript 模块边界。"
version: "1.0.1"
author: "Matt Pocock"
source: "github:mattpocock/skills"
source_url: "https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/in-progress/setup-ts-deep-modules/SKILL.md"
license: "MIT"
tags: ["typescript", "architecture", "dependency-cruiser"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
disable-model-invocation: true
---

# Set Up TypeScript Deep Modules

## When to use

Use when the user explicitly asks to establish public module boundaries in a TypeScript
project. Existing workspace exports and aliases define the starting contract.

## Workflow

1. Identify the module roots, public entry points, tests and implementation folders.
   Resolve existing TypeScript path aliases and package exports before designing rules.

2. List the imports that cross into private paths and decide whether each caller needs a
   supported public entry, a test-only seam or a refactor.

3. Configure dependency-cruiser with a rules file matching the installed version. Add a
   forbidden-import rule for consumers crossing into another module's private files.

4. Use positive and negative fixtures, including same-module access, cross-module public
   imports, workspace aliases and an invalid deep import.

5. Adopt the guard in CI with a deliberate rollout. Clean up known violations or
   narrowly baseline them and keep failures visible for new violations.

## Choose the path

| Situation | Action |
| --- | --- |
| Multiple public files | Declare existing package entry points explicitly. |
| Tests need private helpers | Keep package-local access or expose a deliberate test boundary. |
| Unresolved alias | Fix dependency resolution before interpreting the graph or adding a rule. |

## Example

For a `billing` module exposing `index.ts` and `events.ts`, permit those public paths.
Make a sibling importing `billing/internal/ledger.ts` fail the dependency check while
preserving imports inside `billing`.

```typescript
// In the sibling reporting module, through a supported workspace alias.
import { invoiceReady } from "@app/billing/events"; // expected pass
import { postLedger } from "@app/billing/internal/ledger"; // expected violation
```

## Test the resolver before trusting a clean graph

Build a tiny fixture that exposes one public path and one internal
file. First confirm the graph contains the offending edge. An empty
graph or unresolved alias can make a broken rule appear effective.

| Importer | Target | Expected result |
| --- | --- | --- |
| Billing service | Billing internal ledger | Allowed within the module. |
| Checkout service | Billing public events | Allowed through the declared entry. |
| Checkout service | Billing internal ledger via alias | Rejected with the intended rule name. |
| Checkout service | Same ledger via relative path | Rejected by the same boundary. |

Check type-only imports and test directories against the project's
policy. If a baseline is necessary, record the existing edge set and
confirm that a new consumer of the same private file still fails.

Also check the public re-export chain for an accidental cycle introduced by the replacement import.

## Verify the result

- Run the configured validator against a known pass and a deliberately forbidden import.
- Verify alias resolution and exclude generated or vendor paths only when justified.
- Preserve supported import paths for external callers.

## References

- [Reviewed upstream](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/in-progress/setup-ts-deep-modules/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Dependency-cruiser documentation](https://github.com/sverweij/dependency-cruiser)
