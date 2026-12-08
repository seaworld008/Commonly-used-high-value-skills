---
name: ui-taste
description: 'Critique and refine UI hierarchy, visual consistency, and interaction states with focused visual evidence.'
zh_description: "依据视觉证据改进界面层次、一致性和交互状态。"
version: "1.0.0"
author: "seaworld008"
source: "in-house"
source_url: ""
license: "MIT"
tags: ["ui", "design-review", "visual"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# UI Taste

## When to use

Use for a visual quality pass on an interface or a design brief. Start from the user's
main action, product identity and current design system.

## Workflow

1. Capture the relevant viewport and state. Compare the candidate against the current
   product and any reference the user is authorized to use.

2. Identify the biggest hierarchy problem by describing what competes for attention.
   Adjust typography, grouping, spacing or contrast with an explicit interaction goal.

3. Use existing tokens, components and semantic colors. Reserve departures for an
   identified problem such as inadequate focus visibility or unreadable content density.

4. Check loading, empty, error, success, disabled and focus states for the primary
   workflow. Test overflow with real-length labels and narrow screens.

5. Render an updated view and compare it with the original under the same conditions.
   Confirm the changes improved discoverability without obscuring a secondary action.

## Choose the path

| Situation | Action |
| --- | --- |
| Landing or promotional view | Evaluate reading order, imagery and the main call to action. |
| Operational UI | Evaluate scanning density, data comparison and keyboard navigation. |
| Native iOS conventions | Use `ios-design` for platform-specific interactions and accessibility. |

## Example

For a settings form with several equal-weight buttons, distinguish the save action, move
destructive controls into their own section and test whether focus reaches the error
summary when submission fails.

```text
Before: three equal-weight actions in the settings footer.
Change: reserve the primary emphasis for Save and separate Delete.
Verify: keyboard focus, mobile layout, and the failed-save state.
```

## Verify the result

- Verify visible states at the intended viewport or device size.
- Record the exact screen and state for each finding.
- Use only product-owned or authorized references and assets.

## References

- [Uizze domain distribution](https://uizze.sh/.well-known/agent-skills/index.json)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
