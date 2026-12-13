# Codex tool selection

Read the capabilities and workspace instructions of the active session.
A tool mentioned here may be absent or have different inputs. The shared
skill directory is commonly `~/.agents/skills`. Resolve the loaded skill
from the live catalog, especially with project or plugin installations.

## Delegation

- Follow the user's delegation choice, including a request to work alone.
  If a project requires a specific dispatcher, use that route. Loading
  this guide does not authorize another worker or a config edit.
- When delegation is available and useful, assign bounded ownership,
  relevant evidence and acceptance criteria. Include changes to preserve.
  Avoid sending credentials or unrelated conversation history.
- When the host exposes `spawn_agent`, inspect its context options.
  Choose isolated context for independent review when supported. A
  full-history fork can inherit the parent model and reject overrides.
  Use the host defaults unless an override is authorized and compatible
  with the selected context mode. Do not assume a model name or cost.
- For a correction, reuse the original worker when a supported follow-up
  action exists. Otherwise provide a fresh brief including prior decisions.
- Continue useful independent work. Use host notifications or a bounded
  wait while idle. Check the actual task state on interruption, timeout
  or missing output. A worker summary still needs verification against
  the requested change and current workspace.

## Git and delivery

Inspect the current workspace before creating a checkout or selecting
the integration path.

```bash
git status --short --branch
git worktree list --porcelain
git rev-parse --show-toplevel
git rev-parse --show-superproject-working-tree
git branch --show-current
```

Match the checkout to its worktree record and account for submodules.
An empty branch name can indicate detached HEAD. Check the host's
branch and attachment capabilities before inferring what can be pushed.
Keep the owning checkout associated with its task. Preserve unrelated
worktrees and files, including ignored files during cleanup.

For an authorized PR, verify the head and base, then the checks on
that exact head. If merge was requested, verify the resulting base
commit and any required checks. Report a specific missing permission
only after exhausting supported paths in the authorized scope.
