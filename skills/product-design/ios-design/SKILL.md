---
name: ios-design
description: 'Design native iOS flows. Use when a SwiftUI or UIKit screen needs navigation, keyboard handling, safe areas, Dynamic Type or VoiceOver review.'
zh_description: "设计或审查 iPhone 界面的导航、安全区、动态字体、旁白与输入交互。"
version: "1.0.1"
author: "seaworld008"
source: "in-house"
source_url: ""
license: "MIT"
tags: ["ios", "swiftui", "accessibility"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# iOS Design

## When to use

Use for user flows and UI behavior on iOS, including SwiftUI, UIKit or React Native.
Determine the app's supported iOS versions, device sizes, appearance modes and target
framework.

## Workflow

1. Map top-level destinations and drill-down routes before choosing tabs, navigation
   stacks, sheets or full-screen presentation. Keep back and dismissal behavior
   predictable.

2. Use platform controls when they fit the interaction. Check safe areas, bottom bars
   and keyboard avoidance on small devices and with long localized strings.

3. Preserve accessibility labels, traits, value and reading order. For custom
   interaction, provide an accessible action and an understandable alternative when
   motion is reduced.

4. Review text hierarchy and adaptable layout with large Dynamic Type settings. Test
   active buttons, multiline text, form errors and truncation rather than relying on one
   static render.

5. Verify the happy path and recovery on a simulator or device, using VoiceOver and
   system appearance settings where available.

## Choose the path

| Situation | Action |
| --- | --- |
| Drill-down | Keep navigation history and support a clear return path. |
| Short modal task | Ensure dismissal, cancelled input and keyboard handling are clear. |
| Long scrolling form | Keep focus and validation feedback visible without obscuring the active field. |

## Example

In an edit-profile sheet, test scrolling and keyboard dismissal on the smallest
supported device. At larger text sizes, verify that primary and secondary actions stay
reachable and VoiceOver announces validation errors.

```text
Device/state: small iPhone, largest supported text, editing a field
Action: submit an invalid field, then enable VoiceOver
Expected: inline error visible, focus lands on the error, Save stays reachable
```

## Reproduce a lost edit

Open a saved contact, change its name and present a second sheet for
choosing a photo. Cancel only the picker. The draft should survive and
focus should return to the photo control. Now cancel the entire edit
and reopen the contact to check which values persisted.

| Variation | Observation that changes the fix |
| --- | --- |
| Larger text moves Save offscreen | Check scrolling and the order of actions before shrinking text. |
| Returning from the picker resets the form | Inspect draft ownership and view identity across presentations. |
| The error is visible but silent | Inspect the accessibility tree and focus after the failed submit. |

Repeat the failing step with the keyboard open and the device rotated.
Distinguish a clipped control from a control covered by the keyboard.
A screenshot can demonstrate clipping. It cannot establish the spoken
order, so record what VoiceOver actually announces when available.

## Verify the result

- Capture tested device, OS version, appearance, text size and scenario.
- Verify VoiceOver focus after navigation and failed submission.
- Name simulator-only or device-only behavior that remains unverified.

## References

- [Edit-session test sheet](references/edit-session.md)
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- [Uizze domain distribution](https://uizze.sh/.well-known/agent-skills/index.json)
