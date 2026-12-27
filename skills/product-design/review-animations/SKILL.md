---
name: review-animations
description: 'Review existing CSS, WAAPI or Motion interactions for interrupted transitions, frame drops, reduced motion and misleading feedback. Diagnose or fix a specific interaction when requested.'
zh_description: "审查或修复已有界面动效，定位掉帧、反向跳变、重复点击失效和减少动态效果设置未生效的问题。"
version: "1.0.1"
author: "Emil Kowalski"
source: "https://github.com/emilkowalski/skills"
source_url: "https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/improve-animations"
license: MIT
tags: [animation, motion, ui-engineering, design-review, css, performance, accessibility]
created_at: "2026-11-23"
updated_at: "2026-12-27"
quality: 4
complexity: intermediate
---

# Reviewing Animations

## When to Use

- Auditing UI diffs, CSS transitions/keyframes, WAAPI calls, or Motion/React Spring components for motion craft and frame pacing.
- Diagnosing sluggish easing (`ease-in`), layout-thrashing animations (`width`/`height`/`top`/`left`), missing `prefers-reduced-motion`, or ungated mobile `:hover` effects.
- **Do NOT use** for general non-motion code reviews, backend logic, or static design layout checks without motion.

## Review Workflow

1. Read [STANDARDS.md](STANDARDS.md) for exact easing curves, duration budgets, spring configs, and reduced-motion rules before finalizing any verdict.
2. Inspect each animated property, trigger frequency, `transform-origin`, interruptibility mechanism, and accessibility guard in the diff.
3. For a full review, report observed issues and a verdict. For an authorized fix, verify the original reproduction and adjacent input modes.

```css
/* Target bar: GPU transform + custom ease-out + reduced-motion guard */
.popover {
  transform-origin: var(--transform-origin);
  transition: transform 180ms cubic-bezier(0.23, 1, 0.32, 1), opacity 180ms ease-out;
}
@media (prefers-reduced-motion: reduce) {
  .popover { transition: opacity 150ms ease; }
}
```


## Reproduce before choosing a remedy

For a review, report findings without editing. For a requested fix,
change the smallest interaction that reproduces the failure and run the
same sequence before and after. Use [STANDARDS.md](STANDARDS.md) as
starting values, then check the product's motion tokens and constraints.

| Observation | Test | Acceptance |
| --- | --- | --- |
| Drawer jumps on reversal | Open, close midway, reopen during exit | Retarget from the visible position. The last action wins. |
| Hidden overlay intercepts input | Dismiss, then immediately activate the control behind it | No stale hit area, focus trap or delayed close handler. |
| Scrolling stutters | Compare matching traces with the effect enabled and disabled | Identify actual work in layout, paint, script or compositing. |
| Keyboard feels slow | Repeat the shortcut with reduced motion on and off | The action and focus update immediately. |

For a performance claim, hold viewport, device and workload constant.
Record the slow frame and the work that consumed it. A transform alone
cannot guarantee smooth frames. If traces are unavailable, label the
suspected cost and give a reproduction instead of claiming a gain.

## Review criteria

Treat the timing and easing values below as design defaults. Explain deviations in terms of input latency, comprehension, accessibility or the product brief.

1. **Justified motion.** Every animation must answer "why does this animate?" — spatial consistency, state indication, feedback, explanation, or preventing a jarring change. "It looks cool" on a frequently-seen element is a block.

2. **Frequency-appropriate.** Match motion to how often it's seen. Keyboard-initiated and 100+/day actions get **no** animation. Tens/day gets reduced motion. Occasional gets standard. Rare/first-time can have delight.

3. **Responsive easing.** Entering/exiting elements use `ease-out` or a strong custom curve. `ease-in` on UI is a block — it delays the moment the user watches most. Built-in CSS easings are too weak; expect custom cubic-beziers. Exception: Sonner-style toasts use 400ms `ease`.

4. **Sub-300ms UI.** UI animations stay under 300ms. Modals, drawers, sheets, and toasts are the documented exceptions; anything else slower on a UI element needs justification or it's a finding. Per-element budgets live in [STANDARDS.md](STANDARDS.md).

5. **Origin & physical correctness.** Popovers/dropdowns/tooltips scale from their trigger (`transform-origin`), not center. Never animate from `scale(0)` — start from `scale(0.9–0.97)` + opacity (Modals are exempt — they stay centered.)

6. **Interruptibility.** Rapidly-triggered or gesture-driven motion (toasts, toggles, drags) must be interruptible — CSS transitions or springs that retarget from current state, not keyframes that restart from zero.

7. **GPU-only properties.** Prefer `transform` and `opacity`; `clip-path` and measured height (accordions) are the documented exceptions. Animating `width`/`height`/`margin`/`padding`/`top`/`left` (or Motion `x`/`y`/`scale` shorthands under load on versions before 14.2) is a performance finding.

8. **Accessibility.** `prefers-reduced-motion` is honored (gentler, not zero — keep opacity/color, drop movement). Hover animations are gated behind `@media (hover: hover) and (pointer: fine)`.

9. **Asymmetric enter/exit.** Deliberate actions (a press, a hold, a destructive confirm) animate slower; system responses snap. Symmetric timing on a press-and-release or hold interaction is a finding.

10. **Cohesion.** Motion matches the component's personality and the rest of the product — playful can be bouncier, a dashboard stays crisp. Mismatched personality, or a jarring crossfade where a subtle blur would bridge two states, is a finding. When unsure whether motion feels right, the strongest move is often to delete it.

## Remedial Preference Hierarchy

When proposing fixes, prefer earlier moves over later ones:

1. **Delete the animation** (high-frequency / no purpose / keyboard-triggered).
2. **Reduce it** — shorter duration, smaller transform, fewer animated properties.
3. **Fix the easing** — swap `ease-in`→`ease-out`/custom curve; use a strong cubic-bezier.
4. **Fix the origin/physicality** — correct `transform-origin`; replace `scale(0)` with `scale(0.95)`+opacity.
5. **Make it interruptible** — keyframes → transitions, or a spring for gesture-driven motion.
6. **Move it to the GPU** — layout props → `transform`/`opacity`; shorthand before Motion 14.2 → upgrade or full `transform` string; WAAPI for programmatic CSS.
7. **Asymmetric timing** — slow the deliberate phase, snap the response.
8. **Polish** — blur to mask crossfades, stagger for groups, `@starting-style` for entry, spring for "alive" elements.
9. **Accessibility & cohesion** — add reduced-motion + hover gating; tune to match the component's personality.

## Review output

Use this format for a full review. For a targeted fix, summarize the change and the before/after checks.

### Part 1 — Findings table

Use one row per observed issue. Omit the table if no issues were found.

| Before | After | Why |
| --- | --- | --- |
| `transition: all 300ms` | `transition: transform 200ms var(--ease-out)` | Specify exact properties; `all` animates unintended properties off-GPU |
| `transform: scale(0)` | `transform: scale(0.95); opacity: 0` | Nothing appears from nothing — `scale(0)` looks like it came from nowhere |
| `ease-in` on dropdown | `ease-out` + custom curve | `ease-in` delays the moment the user watches most; feels sluggish |
| `transform-origin: center` on popover | `var(--transform-origin)` (Base UI) | Popovers scale from their trigger, not center (modals are exempt) |

### Part 2 — Verdict

Group remaining commentary by impact tier, highest first. Omit empty tiers.

1. **Feel-breaking regressions** — sluggish easing, comes-from-nowhere, fires on high-frequency/keyboard actions.
2. **Missed simplifications** — animations that should be removed or drastically reduced.
3. **Performance** — non-GPU properties, dropped-frame risks, recalc storms.
4. **Interruptibility & timing** — keyframes where transitions/springs belong; symmetric timing that should be asymmetric.
5. **Origin, physicality & cohesion** — wrong origin, mismatched personality, jarring crossfades.
6. **Accessibility** — reduced-motion and pointer/hover gating.

For an explicit review verdict, block on a reproducible interaction failure,
accessibility regression or violation of a required motion contract. Cite
the location and failing sequence. Distinguish design preferences from
blocking defects. State which input modes and devices remain untested.

Adapted from [Emil Kowalski’s motion review](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/improve-animations) under the [MIT license](LICENSE.upstream.txt).
