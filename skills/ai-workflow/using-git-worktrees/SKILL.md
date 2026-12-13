---
name: using-git-worktrees
description: 'Create or reuse a Git worktree. Use when parallel changes or review need an isolated checkout, or when the user requests worktree setup.'
zh_description: "用于使用 Git worktree 隔离并行开发和审查工作。"
version: "1.0.6"
author: "seaworld008"
source: "github:obra/superpowers"
source_url: "https://github.com/obra/superpowers/blob/main/skills/using-git-worktrees/SKILL.md"
license: MIT
tags: ["git", "worktree", "workflow"]
created_at: "2026-04-13"
updated_at: "2026-12-13"
quality: 4
complexity: "intermediate"
---

# Using Git Worktrees

## Overview

Ensure work happens in an isolated workspace. Prefer your platform's native worktree tools. Fall back to manual git worktrees only when no native tool is available.

**Core principle:** Detect existing isolation first. Then use native tools. Then fall back to git. Never fight the harness.

**Announce at start:** "I'm using the using-git-worktrees skill to set up an isolated workspace."

## Step 0: Detect Existing Isolation

**Before creating anything, check if you are already in an isolated workspace.**

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

**Submodule guard:** `GIT_DIR != GIT_COMMON` is also true inside git submodules. Before concluding "already in a worktree," verify you are not in a submodule:

```bash
# If this returns a path, you're in a submodule, not a worktree — treat as normal repo
git rev-parse --show-superproject-working-tree 2>/dev/null
```

**If `GIT_DIR != GIT_COMMON` (and not a submodule):** You are already in a linked worktree. Skip to Step 2 (Project Setup). Do NOT create another worktree.

Report with branch state:
- On a branch: "Already in isolated workspace at `<path>` on branch `<name>`."
- Detached HEAD: "Already in isolated workspace at `<path>` (detached HEAD, externally managed). Branch creation needed at finish time."

**If `GIT_DIR == GIT_COMMON` (or in a submodule):** You are in a normal repo checkout.

Check whether isolation is necessary for the requested work. Follow the
host and repository rules for location, registration and ownership.
If a clean checkout already meets the task's needs, reuse it. Respect
a request to stay in place. When the required isolation conflicts with
that request, explain the specific conflict before writing.

Capture the starting commit and the branch or detached state so later
review can distinguish work created here from pre-existing changes.

## Step 1: Create Isolated Workspace

### 1a. Host-managed worktrees

Use the mechanism required by the host. Check the returned path, branch
and base commit. If the host expects registration of a Git-created
checkout, complete registration before using it. A checkout managed by
another task should remain under its owner's control.

### 1b. Git Worktree Fallback

**Only use this if Step 1a does not apply** — you have no native worktree tool available. Create a worktree manually using git.

#### Directory Selection

Follow this priority order. Explicit user preference always beats observed filesystem state.

1. **Check your instructions for a declared worktree directory preference.** If the user has already specified one, use it without asking.

2. **Check for an existing project-local worktree directory:**
   ```bash
   ls -d .worktrees 2>/dev/null     # Preferred (hidden)
   ls -d worktrees 2>/dev/null      # Alternative
   ```
   If found, use it. If both exist, `.worktrees` wins.

3. **If there is no other guidance available**, default to `.worktrees/` at the project root.

#### Safety Verification (project-local directories only)

**MUST verify directory is ignored before creating worktree:**

```bash
git check-ignore -q -- "${LOCATION:?Set the selected project-local directory}/"
```

If the selected location is visible to Git, choose an allowed location outside the checkout or use the repository's local exclude file within the task's permissions. Repeat the check on the selected local directory before creating the worktree.

**Why critical:** Prevents accidentally committing worktree contents to repository.

#### Create the Worktree

```bash
# Determine path based on chosen location
path="$LOCATION/$BRANCH_NAME"

git worktree add "$path" -b "$BRANCH_NAME" && cd "$path" || exit 1
```

If creation fails, continue writes only in a workspace already verified to meet the isolation requirement. Otherwise report the failed operation and continue only read-only investigation.

## Step 2: Project Setup

For isolation alone, no dependency setup is needed. When parallel worktrees run dev servers, databases, Docker Compose stacks, or monorepo sparse checkouts, read [Parallel Environment Isolation](references/parallel-env-isolation.md) for port allocation, DB isolation, and sparse-checkout templates. When authorized execution requires dependencies, inspect the project scripts, lockfile and toolchain, then run the project's documented locked install or build in the verified worktree.

## Step 3: Verify Clean Baseline

For implementation or testing, run the relevant project baseline in the isolated worktree:

```bash
# Use project-appropriate command
# Example for a Node project with a test script
npm test
```

**If tests fail:** Capture the baseline and investigate relevant failures. Continue independent work and report blockers that affect acceptance.

**If tests pass:** Continue the authorized task. Report readiness when workspace setup itself is the deliverable.

### Report

```
Worktree ready at <full-path>
Tests passing (<N> tests, 0 failures)
Ready to implement <feature-name>
```

## Quick Reference

| Situation | Action |
|-----------|--------|
| Already in linked worktree | Skip creation (Step 0) |
| In a submodule | Treat as normal repo (Step 0 guard) |
| Native worktree tool available | Use it (Step 1a) |
| No native tool | Git worktree fallback (Step 1b) |
| `.worktrees/` exists | Use it (verify ignored) |
| `worktrees/` exists | Use it (verify ignored) |
| Both exist | Use `.worktrees/` |
| Neither exists | Check instruction file, then default `.worktrees/` |
| Directory not ignored | Select an allowed location or use a local exclusion, then verify |
| Creation denied | Preserve isolation and report the blocker |
| Baseline fails | Record the failed checks before attributing failures to the change |
| Isolation only | Skip runtime setup |

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "I'm obviously not in a worktree — no need to check" | Run Step 0. Harness-created isolation and submodules both fool eyeballing; the detection commands settle it. |
| "`git worktree add` is quicker than hunting for a native tool" | A native tool (e.g. `EnterWorktree`) owns placement, branching, and cleanup. Bypassing it is the #1 mistake — it creates phantom state your harness can't see or manage. |
| "The worktree directory is surely ignored already" | Run `git check-ignore`. An unignored worktree directory commits the whole tree into the repo. |
| "Any directory name works" | Explicit instructions beat an existing project-local directory, which beats the `.worktrees/` default. |
| "The workspace is fresh, so the baseline passes" | For checks relevant to the task, record the actual result or mark them untested. |
