---
name: harness-eval
description: Evaluate coding-agent behavior with and without engineering-first using controlled tasks.
license: MIT
---

# Harness Eval

Compare exactly two conditions: the same coding agent without engineering-first and with engineering-first. Freeze model, settings, tool access, initial codebase, task and evaluation criteria as far as available; record unavoidable differences. Before runs define task cases, objective checks, negative controls, exclusion rules and promotion criteria. Use isolated equivalent workspaces and organic user prompts that do not disclose the grading rubric or other condition. Include simple tasks, conformance, reuse, adaptive depth and activation positive/negative cases. Pilot to detect floor or ceiling effects. Run repeat trials when variability could affect the decision. Grade deterministic checks first, then a blinded independent evaluator when available; do not present self-assessment as independent. Inspect actual artifacts and available traces for activation, treatment adherence and contamination without accessing unrelated sessions. Report all assigned runs, dropouts, spread, observed context/token usage when measurable, reproducible evidence and inconclusive results. Do not compare pstack or an earlier agent-stack as an eval arm, and do not claim improvement from unmeasured outcomes.


Hide rubric and treatment identity from candidates, and strip identifying paths and model names from artifacts before judging. A single judge should assess both conditions on the same scale; for pairwise judgments swap presentation order, treat order flips as inconclusive and inspect length bias. Verify what was actually read from available traces, not claims of compliance. Count assigned runs and dropouts before reporting any subset. If independence, trace access or comparable environments are unavailable, record the limitation instead of claiming a valid blinded result.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
