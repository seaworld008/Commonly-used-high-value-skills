---
name: hyperframes-creative
description: 'Plan a HyperFrames video from a brief. Use for concept development, storyboard, shot selection, captions and review of the complete rendered sequence.'
zh_description: "从需求出发制作 HyperFrames 原创视频，涵盖分镜、素材、字幕与渲染验收。"
version: "1.0.1"
author: "HeyGen"
source: "github:heygen-com/hyperframes"
source_url: "https://github.com/heygen-com/hyperframes/blob/06dfdbda34a8132b4062b17ec05f5689b6abd5b4/skills/hyperframes/references/storyboard-format.md"
license: "Apache-2.0"
tags: ["hyperframes", "storyboard", "video"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# HyperFrames Creative

**Modification notice.** This repository adapted the upstream HyperFrames
material and rewrote its structure, examples, and verification steps.

## When to use

Use for creative direction and video production with HyperFrames. Establish audience,
one core message, duration, canvas orientation, delivery format and rights to source
assets.

## Workflow

1. Prepare a storyboard with the job of each beat, what appears on screen, approximate
   timing and voiceover or caption intent. Look for an obvious missing proof or payoff
   before building scenes.

2. Choose visual treatment consistent with the user's brand and content. Use assets the
   user owns or is permitted to use, and keep source details in an asset list.

3. Implement the storyboard using independently previewable compositions or shots. Keep
   captions readable and check framing with the actual aspect ratio rather than a
   cropped desktop screenshot.

4. Build timing and transitions with `hyperframes-animation` when needed. Review a
   contact sheet and a short video preview before spending time on the full render.

5. Render the requested delivery format. Verify the final video at normal speed, inspect
   boundary frames, check audio and compare runtime against the brief.

## Choose the path

| Situation | Action |
| --- | --- |
| Explainer | Open with the viewer's question, demonstrate a concrete example and end with the takeaway. |
| Product demo | Show the real flow and give viewers time to read important controls. |
| Silent social clip | Make captions and visual proof sufficient without narration. |

## Example

For a short onboarding explainer, board a problem shot, a focused demonstration and one
finish screen. Separate narration copy from scene timings so a voiceover revision does
not silently shift all other beats.

```text
## Frame 1 — Show the problem
- duration: 3s
- scene: One clear screen with the problem visible
- voiceover: Introduce the specific user problem

## Frame 2 — Show the result
- duration: 5s
- scene: Demonstrate the improved flow and outcome
```

## Turn a feature brief into a cut list

For a twelve-second demonstration, identify one observable outcome
and choose shots that explain it without narration. Use synthetic data
for the example and keep the important change inside the target crop.

| Range | Shot purpose | Review cue |
| --- | --- | --- |
| 0–3 seconds | Show an unsorted inbox | The problem is readable before movement begins. |
| 3–7 seconds | Apply one filter | The action and affected list stay in view together. |
| 7–12 seconds | Hold the resulting list | The result remains legible with captions enabled. |

Play the sequence muted, then with audio. If the viewer needs narration
to identify the change, revise the framing or hold before adding more
text. A timing defect confined to one existing shot belongs in the
animation pass. Preserve approved shots around it.

## Verify the result

- Link the storyboard and identify output duration, fps and canvas size.
- Verify captions, audio levels and first/final frame.
- Track media attribution and permissions together with the editable project.

## References

- [Reviewed upstream](https://github.com/heygen-com/hyperframes/blob/06dfdbda34a8132b4062b17ec05f5689b6abd5b4/skills/hyperframes/references/storyboard-format.md) and [distribution license](LICENSE.upstream.txt).
- [HyperFrames documentation](https://hyperframes.heygen.com/)
