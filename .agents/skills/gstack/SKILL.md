---
name: gstack
description: >-
  Garry Tan's GStack sprint workflow (garrytan/gstack). Turns the agent into a
  virtual engineering team across Think, Plan, Build, Review, QA, and Ship phases.
---

# Garry Tan's GStack (garrytan/gstack)

Structured sprint lifecycle for shipping high-craft software:

## Roles & Phases
1. **Think (`/office-hours`)**: Pressure-test the problem, user need, and scope before coding.
2. **Plan (`/plan-ceo-review`, `/plan-eng-review`, `/plan-design-review`)**:
   - **CEO**: Does this move the needle for the user/visitor?
   - **Eng**: Are there edge cases, race conditions, or architectural traps?
   - **Design**: Are typography, spacing, contrast, alignment, and mobile ergonomics cohesive?
3. **Review (`/review`)**: Pre-landing diff review for production-breaking bugs, security flaws, and silent regressions. Claims need evidence.
4. **QA (`/qa`)**: Drive a real headless Chrome browser (Playwright) across desktop & mobile viewports, light & dark themes, checking console errors, 404s, layout overflow, and interactive flows.
5. **Ship (`/ship`)**: Verify clean diff, synchronized cache/service-worker versions, passing QA checks, and clean git commit.
