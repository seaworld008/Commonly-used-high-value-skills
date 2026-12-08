---
name: vercel-composition-patterns
description: 'Refactor React component APIs with composition, scoped providers, and explicit variants when prop combinations become hard to maintain.'
zh_description: "用 React 组合、局部 Provider 和明确变体改善复杂组件接口。"
version: "1.0.0"
author: "seaworld008"
source: "in-house"
source_url: ""
license: "MIT"
tags: ["react", "composition", "components"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Vercel Composition Patterns

## When to use

Use when designing or refactoring a React component family whose props combine multiple
responsibilities. Inspect callers and existing component contracts before changing
public APIs.

## Workflow

1. List independent axes such as state ownership, layout slot, visual variant and
   optional behavior. Identify invalid combinations and props that really select
   different components.

2. Prefer explicit specialized components for mutually exclusive behaviors. Keep a
   shared primitive for reusable visuals and interaction semantics.

3. Expose slots or children where consumers need composition. Keep normal data props for
   simple inputs. Use context for state genuinely shared between related parts.

4. Define controlled and uncontrolled behavior deliberately, and keep focus handling and
   accessible names near the owning interactive component.

5. Migrate a real call site while preserving the old path as needed. Check existing
   variants and interaction semantics before consolidating the implementation.

## Choose the path

| Situation | Action |
| --- | --- |
| Small visual difference | Use a constrained variant prop. |
| Several interchangeable areas | Use explicit slots or child composition. |
| Coordinated component family | Use a provider scoped to the nearest owning root. |

## Example

For an editor with inline and modal versions, create two variants with their own submit
and focus behaviors. Share form fields and state logic without forcing callers to set
mutually incompatible layout flags.

```tsx
<Editor>
  <Editor.Fields />
  <Editor.Actions><SaveButton /></Editor.Actions>
</Editor>
```

## Verify the result

- Verify representative call sites, type inference and accessibility behavior.
- Test provider placement, keyboard interactions and controlled state updates.
- Keep server/client boundaries explicit when using React frameworks.

## References

- [React sharing state](https://react.dev/learn/sharing-state-between-components)
- [React passing data deeply with context](https://react.dev/learn/passing-data-deeply-with-context)
- [Vercel candidate source](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns)
