---
name: diagnosing-bugs
description: 'Diagnose intermittent bugs. Use when a failure is hard to reproduce or a performance regression needs measured trials, controls and a discriminating probe.'
zh_description: "用稳定复现、可证伪假设与回归验证排查复杂缺陷和性能退化。"
version: "1.0.1"
author: "Matt Pocock"
source: "github:mattpocock/skills"
source_url: "https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/engineering/diagnosing-bugs/SKILL.md"
license: "MIT"
tags: ["debugging", "diagnosis", "performance"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Diagnosing Bugs

## When to use

Use for a hard-to-reproduce behavior or a performance regression. Identify the
user-visible symptom, target revision, input and environment before suggesting changes.

## Workflow

1. Create a repeatable pass/fail signal at the closest seam that captures the symptom.
   Use a small fixture or replay and record how often the symptom reproduces.

2. Verify the signal goes red on the reported problem and stays green for a known-good
   control. Use trace IDs and redact tokens or sensitive data before saving diagnostics.

3. Rank a few concrete hypotheses with different predicted observations. Change one
   variable or collect one scoped measurement to distinguish them.

4. Find the behavior boundary that accounts for the evidence. For timing issues
   distinguish wall time, retries, latency percentile, queueing and external dependency
   delays.

5. For diagnosis only, present the evidence and a proposed test. When repair is in scope, implement the smallest fix that preserves callers. Re-run the failing scenario,
   control and relevant suite and report observed limits.

## Choose the path

| Situation | Action |
| --- | --- |
| Intermittent failure | Measure an event rate across repeated trials. |
| Regression between revisions | Bisect with a stable signal after controlling environment differences. |
| Known cause | Verify the actual affected call path before applying the fix. |

## Example

For a slow API after deployment, replay one sanitized request with a fixed fixture,
compare the same code and data across revisions, and instrument the suspect dependency
only after the signal distinguishes the regression.

```text
Hypothesis: the client retries on a validation error.
Prediction: one invalid request creates more than one backend attempt.
Probe: add a synthetic request ID and count attempts in the test trace.
Control: a valid request creates one attempt.
```

## Make an intermittent failure testable

A queue test fails 3 times in 40 runs on a busy runner. Keep revision,
seed, worker count, timeout and fixture size with each run. Compare the
same revision with one worker, then restore concurrency before changing
the code. Lower load can hide a race without explaining it.

| Prediction | Discriminating observation |
| --- | --- |
| Two workers claim one item | Both traces show a successful claim before the first completion. |
| A deadline expires in the queue | Affected items wait longer before work starts. |
| An assertion reads stale state | Completion precedes a read of an older revision. |

If duplicate claims explain the symptom, force that interleaving with
a controlled barrier in a local test. Show the failure on the baseline
and run the same case after the repair. Report counts and remaining
uncertainty when only statistical reproduction is possible.

## Verify the result

- Show the verified causal link and the observation that ruled out alternatives.
- Provide baseline and post-fix results under comparable conditions.
- Avoid production debugging writes or unsanitized telemetry outside the authorized
  scope.

## References

- [Reviewed upstream](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/engineering/diagnosing-bugs/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Git bisect documentation](https://git-scm.com/docs/git-bisect)
