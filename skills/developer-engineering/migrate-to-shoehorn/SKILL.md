---
name: migrate-to-shoehorn
description: Migrate TypeScript test fixtures to Shoehorn. Use when broad casts hide missing fields or tests need intentionally malformed inputs.
zh_description: "将 TypeScript 测试夹具从宽泛断言迁移到 Shoehorn 的受检部分值或显式无效输入。"
version: "1.0.1"
author: "Matt Pocock"
source: "github:mattpocock/skills"
source_url: "https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/migrate-to-shoehorn/SKILL.md"
license: "MIT"
tags: ["typescript", "tests", "shoehorn"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Migrate To Shoehorn

## When to use

Use for test fixture migration in TypeScript, especially when `as SomeType` hides
missing fixture fields. Confirm that partial input is appropriate for what the test
actually exercises.

## Workflow

1. Inventory casts in test files and group them by purpose. Keep runtime validation and
   production data shape enforcement outside this migration.

2. First prefer a normal fixture factory or a structurally correct object when the test
   depends on the full type. Use `fromPartial` for a narrow subset of properties in a
   test fixture.

3. Use `fromAny` only when the test deliberately supplies malformed input. Keep the
   invalid property explicit and assert the expected validation failure.

4. Add the package as a development dependency with the existing manager, reuse
   established test helpers and avoid moving helpers into production modules.

5. Run typecheck and the affected tests after each batch. Add a discriminating fixture
   only when the old test's assertion was too weak to protect the intended behavior.

## Choose the path

| Situation | Action |
| --- | --- |
| Complete fixture required | Keep a complete object or factory. |
| Valid partial fixture | Use `fromPartial` with the minimum relevant fields. |
| Invalid-value test | Use `fromAny` deliberately and assert the rejected outcome. |

## Example

For a handler whose test only reads `request.body.id`, use a checked partial fixture
containing that property. For a type error case, make the invalid identifier value
explicit and assert the returned rejection.

```typescript
import { fromPartial } from "@total-typescript/shoehorn";

// The test handler reads only body.id.
await handler(fromPartial({ body: { id: "order-42" } }));
```

## Preserve what the test proves

Suppose a formatter reads a customer's name and a pricing rule later
starts reading the account tier. A partial fixture containing only the
name can still compile while the rule silently takes its fallback branch.
Inspect property reads along the exercised path before replacing a cast.

| Test intent | Better fixture |
| --- | --- |
| Formats the display name | Supply only the name and vary whitespace or casing. |
| Calculates a tier discount | Use complete priced inputs for two tiers and compare totals. |
| Rejects a missing tier | Supply a deliberately invalid object at the validation boundary and assert the exact error. |

Temporarily change a decisive fixture field in a local run. If the test
still passes, check the assertion or branch selection. Keep the malformed
fixture local to its negative test so normal callers retain type checking.

## Verify the result

- Verify test-only imports and that production bundles do not depend on Shoehorn.
- Preserve assertions, test discovery and TypeScript errors that should remain visible.
- Avoid substituting invalid fixtures into successful integration or contract tests.

## References

- [Reviewed upstream](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/migrate-to-shoehorn/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Shoehorn source and usage](https://github.com/total-typescript/shoehorn)
