---
name: vercel-composition-patterns
description: 'Refactor React component APIs. Use when boolean props produce invalid combinations or several children need shared state, slots or a scoped provider.'
zh_description: "通过 React 组件组合、局部 Provider 和明确变体，减少互斥布尔属性。"
version: "1.0.1"
author: "seaworld008"
source: "in-house"
source_url: ""
license: "MIT"
tags: ["react", "composition", "components"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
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

## Migrate a caller without losing state

Consider a search picker used both inline and in a dialog. Map each
existing caller to its owner of selection, draft text and dismissal.
Move the trigger and dialog shell out of the shared results component
before extracting state. A wrapper can translate the old props during
migration while existing consumers still compile.

| Interaction | Regression to catch |
| --- | --- |
| Parent declines a controlled selection | The visible value continues to match the parent value. |
| User clears the current selection | An explicit empty value does not switch ownership modes. |
| Two pickers are mounted | Selecting an option in one leaves the other unchanged. |
| Dialog closes and reopens | Focus returns to its trigger and the draft follows the agreed reset policy. |

Repeat the same interaction through the legacy wrapper and the composed
API. Check callback count, order and payload as well as the final text.
A snapshot alone misses double submission and cross-instance leakage.

## Verify the result

- Verify representative call sites, type inference and accessibility behavior.
- Test provider placement, keyboard interactions and controlled state updates.
- Keep server/client boundaries explicit when using React frameworks.

## References

- [Controlled picker test cases](references/picker-contract.md)
- [React sharing state](https://react.dev/learn/sharing-state-between-components)
- [React passing data deeply with context](https://react.dev/learn/passing-data-deeply-with-context)
- [Vercel candidate source](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns)
