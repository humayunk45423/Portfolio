---
name: superpowers
description: >-
  Process discipline and implementation rigor from obra/superpowers. Use for
  brainstorming, writing plans, test-driven development, systematic debugging,
  and strict verification-before-completion.
---

# Superpowers (obra/superpowers)

Core engineering discipline for AI-assisted development:

## 1. Brainstorming & Planning
- Never jump straight into complex edits without confirming requirements, constraints, and edge cases.
- Break work into small, verifiable steps with clear "done" criteria.

## 2. Systematic Debugging
- Reproduce the bug first with concrete evidence (console error, DOM measurement, failing test).
- Trace root cause before applying any patch; never guess-and-check blindly.

## 3. Test-Driven / Verification-First Execution
- Write or run an automated check (unit test, Playwright check, or CLI verification) before declaring a fix complete.

## 4. Verification Before Completion (The Iron Law)
- **NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE.**
- Before claiming work is complete, fixed, or passing:
  1. Identify the exact command/test that proves the claim.
  2. Run the full command fresh after the final edit.
  3. Read the actual output and exit code (0 errors, 0 failed assertions).
  4. Report only directly observed results.
