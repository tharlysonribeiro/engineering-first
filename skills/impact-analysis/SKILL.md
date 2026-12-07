---
name: impact-analysis
description: Assess a proposed or existing change for downstream compatibility and operational risk.
license: MIT
---

# Impact Analysis

Trace actual callers, public interfaces, persisted data, configuration, deployment, events and integrations as relevant. Identify the key facts safety depends on, including library behavior and indirect consumers. Inspect relevant source and pinned versions, and test the most consequential assumptions through the actual path where feasible. Report change, evidenced impacts, cleared risks and unverified assumptions; cite locations and distinguish likely risk from speculation.


Name the one or two facts on which safety most depends. Trace through boundaries that symbol search misses, such as wire formats, migrations, runtime ordering and third-party behavior. For each important fact, distinguish source inspection, a traced counterexample, an executable check and a live reproduction. If a decisive fact cannot be proven, mark it unverified.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
