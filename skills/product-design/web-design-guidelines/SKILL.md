---
name: web-design-guidelines
description: 'Audit a web page against UI guidelines. Use for a file-level review of form behavior, keyboard navigation, focus, responsive layout and error recovery.'
zh_description: "审查网页交互、无障碍、表单和响应式状态，输出带文件位置的修复项。"
version: "1.0.1"
author: "Vercel"
source: "github:vercel-labs/web-interface-guidelines"
source_url: "https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md"
license: "MIT"
tags: ["web", "accessibility", "ux-review"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Web Design Guidelines

## When to use

Use for a focused web interface review. Establish pages, traffic-critical flows,
viewports and accessibility target from the user's scope and the project conventions.

## Workflow

1. Inventory the files and rendered routes that implement the selected flow. Start with
   the most consequential interaction, such as sign-in, checkout or a submit form.

2. Check semantic controls, accessible names, keyboard reachability, focus order and
   focus restoration. Analyze connections between markup and runtime behavior before
   attributing a failure.

3. Exercise form labels, keyboard input, validation, disabled states and narrow layouts.
   Check overflow, responsive content, asynchronous errors and reduced-motion handling
   where relevant.

4. Report findings with file and line when source is available. Include the user-visible
   effect, reproduction context and the smallest plausible fix.

5. Distinguish code inspection from runtime observation. Verify repaired checks under
   the same browser and interaction conditions.

## Choose the path

| Situation | Action |
| --- | --- |
| Static finding | Cite component source and explain the resulting concern. |
| Runtime finding | Record route, inputs, viewport and the observed behavior. |
| Conformance claim | Match evidence to the applicable standard and tested scope. |

## Example

`src/forms/Invite.tsx:42` — the icon-only submit control has no accessible name. Add
text or an appropriate accessible label and test keyboard activation in the invite flow.

```text
Location: src/forms/Invite.tsx:42
Finding: the icon-only submit control has no accessible name.
Verify: tab to the control and inspect its name in the accessibility tree.
```

## Trace one failed submission

Start on a narrow viewport with the keyboard as the only input.
Submit an incomplete form, correct the first invalid field and retry.
Map each observation to the component or event handler responsible.

| Step | Evidence to collect |
| --- | --- |
| Submit | Check whether the pending state prevents duplicate requests and preserves entered values. |
| Error arrives | Verify the message is associated with the field and the user can reach it. |
| Retry | Confirm the pending state clears and the corrected value reaches the request. |
| Success | Check focus placement and the next available action. |

A useful finding includes route, state, reproduction, impact and source
location. Mark a suspected focus issue as unverified when reviewing code
alone. For a screenshot-only critique, limit conclusions to visible
layout and contrast and identify the interaction evidence still needed.

## Verify the result

- Cover keyboard, focus and at least one narrow viewport for a UI flow.
- Record context for every reported issue and avoid manufacturing line numbers.
- Use the runtime browser skill when observed behavior is important.

## References

- [Reviewed upstream](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) and [distribution license](LICENSE.upstream.txt).
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [Vercel skill entry](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines)
