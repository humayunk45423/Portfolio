---
name: claude-mem
description: >-
  Persistent cross-session memory workflow from thedotmack/claude-mem. Use to
  record architectural decisions, bugfix history, and project state in
  .agents/MEMORY.md and search past context before re-investigating.
---

# Claude-Mem (thedotmack/claude-mem)

Persistent cross-session project memory so context is never lost between sessions.

## 3-Step Lookup Workflow
1. **Search Index First**: Read `.agents/MEMORY.md` before doing broad codebase searches for past decisions, design tokens, or previous fixes.
2. **Inspect Timeline / Details**: Check the relevant entry's timestamp, affected files, and rationale.
3. **Verify Against Disk**: Confirm current file contents before acting on historical notes.

## Recording Observations
After completing significant features, architectural changes, or audits, append a concise structured observation to `.agents/MEMORY.md` containing:
- **Date & Cache Version** (e.g., `v=48`)
- **Type** (`feature` | `bugfix` | `decision` | `security` | `audit`)
- **Summary** (what changed and why)
- **Files** (exact paths modified)
