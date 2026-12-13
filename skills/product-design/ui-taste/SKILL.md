---
name: ui-taste
description: 'Review an existing screen for visual hierarchy. Use when a screenshot or prototype feels cluttered, inconsistent or hard to scan, or when a key action is hard to find.'
zh_description: "依据视觉证据改进界面层次、一致性和交互状态。"
version: "1.0.1"
author: "seaworld008"
source: "in-house"
source_url: ""
license: "MIT"
tags: ["ui", "design-review", "visual"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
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

## Compare competing layouts

For an invoice list, give the viewer one task, such as finding the
oldest unpaid item and opening its details. Compare two states with
the same data, viewport, zoom and loaded fonts. Mark the first cue
for status, the date column and the click target.

| Observed problem | Smallest change worth testing |
| --- | --- |
| Colored tags dominate every row | Reserve emphasis for exceptions and keep a readable status label. |
| Values shift with longer customer names | Align numeric columns and make wrapping predictable. |
| Row actions disappear without hover | Check keyboard and touch access to the same operation. |

Check the longest row, an overdue item and a paid item after the change.
Keep a favorable finding if the current layout already works. Distinguish
a visible defect from a taste preference and avoid claiming a faster
completion time without a timed task.

For a critique request, return annotated observations. Change source or
design files only when editing is part of the assignment.

## Verify the result

- Verify visible states at the intended viewport or device size.
- Record the exact screen and state for each finding.
- Use only product-owned or authorized references and assets.

## References

- [Paired screen comparison](references/comparison.md)
- [Uizze domain distribution](https://uizze.sh/.well-known/agent-skills/index.json)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
