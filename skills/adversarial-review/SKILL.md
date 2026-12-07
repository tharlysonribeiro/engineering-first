---
name: adversarial-review
description: Challenge a change or design by looking for concrete counterexamples and regressions.
license: MIT
---

# Adversarial Review

State the intent and boundaries. Form competing failure hypotheses and seek independent reviewers when the stakes justify them and the host allows it. Give each the same scope and prohibit unrelated writes. Reproduce relevant counterexamples with the actual code or a defensible probe; rerun consequential findings. Report expected versus observed behavior, evidence and impact. Keep plausible but untested risks separately labeled. Do not fix findings unless authorized.


Give reviewers isolated outputs or read-only scopes and the same intended behavior and constraints. Independently rerun credible reproduction commands, merge findings that share a root cause and report expected versus actual results. If execution is unsafe or unavailable, report a reasoned risk separately rather than calling it reproduced.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
