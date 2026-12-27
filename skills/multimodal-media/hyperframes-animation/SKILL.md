---
name: hyperframes-animation
description: 'Animate an existing HyperFrames composition. Use when adjusting keyframes, easing, scene transitions, frame timing or synchronization with audio.'
zh_description: "为 HyperFrames 合成制作并验证可逐帧重现的动画、节奏和转场。"
version: "1.0.2"
author: "HeyGen"
source: "github:heygen-com/hyperframes"
source_url: "https://github.com/heygen-com/hyperframes/blob/06dfdbda34a8132b4062b17ec05f5689b6abd5b4/skills/hyperframes/references/motion.md"
license: "Apache-2.0"
tags: ["hyperframes", "motion", "video"]
created_at: "2026-12-08"
updated_at: "2026-12-27"
quality: 2
complexity: "intermediate"
---

# HyperFrames Animation

**Modification notice.** This repository adapted the upstream HyperFrames
material and rewrote its structure, examples, and verification steps.

## When to use

Use for animation inside an existing or approved HyperFrames composition. Identify the
installed runtime, output frame rate, composition size and shots affected.

## Workflow

1. Convert the edit into timed beats. Assign each animated element an initial, settled
   and exit state, and map it to an absolute timeline position.

2. Use the runtime-supported seekable animation mechanism. Avoid elapsed wall time,
   unpredictable randomness and callbacks that assume earlier frames were evaluated.

3. Align motion with the shot's purpose. Give text a stable reading interval, choose
   easing based on arrival or exit and avoid placing critical content in fast
   transitions.

4. Check start and end boundaries, overlapping elements, layering and visibility. If
   working to music, calculate each beat from the same clock to avoid accumulated
   rounding error.

5. Run the installed runtime's preview and checks, then render a short affected range
   when supported. Compare frames around cuts and confirm the same timestamp renders
   consistently.

## Choose the path

| Situation | Action |
| --- | --- |
| Scene entrance | Establish what enters and settles before prioritizing supporting elements. |
| Transition | Use shared visual continuity or a meaningful cut. |
| Repeated layout state | Parameterize timing and track ownership to avoid conflicting tweens. |

## Example

For a title appearing on a 30 fps timeline, inspect early, settled and exit frames
separately. If text is still moving during reading time, adjust the hold before changing
the global speed.

```bash
hyperframes --version
hyperframes lint --help
```

## Check a cut frame by frame

At 30 frames per second, a cut scheduled at 2 seconds starts on
zero-based frame 60. In a half-open interval the outgoing shot owns
frame 59 and the incoming shot owns frame 60. Inspect frames 59, 60
and 61 to distinguish a blank transition from an intended overlap.

- Seek directly to frame 60 from the start and from the end. Different
  output at the same timestamp suggests state inherited from playback.
- Render the range twice with matching fonts and media readiness.
  Check scene visibility, opacity and transform separately before
  introducing another transition.
- When a cue occurs between frames, round its absolute position once
  using the project's convention. Derive later positions from the
  original clock to keep small rounding errors from accumulating.

For a crossfade, specify both opacity curves and check the midpoint against the intended combined exposure.

For connected writing systems such as Arabic, animate a whole word
or line so glyphs remain joined. Compare the settled frame with the
original typeset text and verify reading order with the final font.

Compare frames immediately before, at and after the cut in the delivered
color space. For HDR footage, verify that blur survived encoding. Preserve
HDR when required and use a cut or transform if a filter is unsupported.
Do not silently change the requested color space to retain an effect.

## Verify the result

- Record fps, dimensions, runtime version and inspected timestamps.
- Check first, cut-boundary and final frames and sample audio alignment.
- Use authorized source assets and omit sample media whose redistribution rights are
  unclear.

## References

- [Reviewed upstream](https://github.com/heygen-com/hyperframes/blob/06dfdbda34a8132b4062b17ec05f5689b6abd5b4/skills/hyperframes/references/motion.md) and [distribution license](LICENSE.upstream.txt).
- [HyperFrames documentation](https://hyperframes.heygen.com/)
