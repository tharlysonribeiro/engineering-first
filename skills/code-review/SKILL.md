---
name: code-review
description: Review code changes for correctness, maintainability, contracts, conformance and verification.
license: MIT
---

# Code Review

Establish scope and intended behavior. Read the diff, surrounding code, callers and relevant tests. Inspect functional correctness, security, contracts, project conventions, reuse, unnecessary abstraction, cognitive load and adequacy of checks. Use codebase-conformance when local consistency needs focused assessment; use impact-analysis for downstream effects. Each finding needs a location, mechanism, consequence and proportionate remedy. Separate confirmed defects from unverified risks and optional improvements; avoid cosmetic preferences. Do not modify files unless asked.


Resolve related skills from the installed catalog; if unavailable, do the relevant checks directly and report any missing independent review.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
