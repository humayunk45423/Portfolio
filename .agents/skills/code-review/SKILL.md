---
name: code-review
description: >-
  High-signal code review workflow from anthropics/claude-plugins-official.
  Use when reviewing local changes, git diffs, or pull requests for concrete
  bugs, logic errors, regressions, and rule compliance.
---

# Code Review (anthropics/claude-code)

High-signal, low-noise code review process:

## Review Scope & Signal Rules
Flag **only HIGH SIGNAL issues**:
- Syntax, parse, or build errors; missing imports or unresolved references.
- Definite logic errors or regressions (wrong output, broken edge cases, race conditions, null/undefined confusion).
- Unambiguous violations of workspace rules (e.g., `.agents/rules/workspace-rules.md`).
- Concrete security flaws (XSS, unsafe DOM sinks, broken `rel` attributes, leaked secrets).

Do **NOT** flag:
- Subjective style nitpicks or speculative "what-if" guesses without a reachable trigger.
- Pre-existing intentional design choices.

## Steps
1. **Inspect Changes / Target Files**: Read `git diff` (or the target files) and directly affected callers/styles.
2. **Parallel Independent Passes**:
   - **Pass A (Rules Compliance)**: Check against `.agents/rules/workspace-rules.md` and project conventions (e.g., cache version sync across `index.html`, `files.html`, `404.html`, `sw.js`).
   - **Pass B (Bug & Edge-Case Scan)**: Check JS event handlers, DOM selectors, CSS specificity collisions, and service worker caching.
   - **Pass C (Security & Links)**: Check `innerHTML`, `eval`, external `target="_blank"` links (`rel="noopener noreferrer"`), and CSP headers.
3. **Validate Every Finding**: Verify each issue against the actual file on disk (`path:line`) before reporting or fixing.
4. **Fix & Verify**: Apply minimal, targeted fixes and re-run verification checks.
