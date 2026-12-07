---
name: benchmark-review
description: Assess whether a benchmark supports a performance claim or decision.
license: MIT
---

# Benchmark Review

Define the decision, measured quantity and acceptable noise before evaluating. Read the measurement method and check whether work actually happened and results were correct. Compare realistic configurations, workloads, cache and warmup; count errors. Repeat and alternate runs where appropriate, report median and spread, and identify the limiting resource using measured evidence. Check physical limits and end-to-end relevance. Call the result inconclusive when work, correctness, comparability or noise cannot be established.


For consequential comparisons inspect the timing region, load generator and physical limits. Verify that lazy or cached work was actually executed and that failures are counted. Alternate comparable runs to reduce drift, and compare any microbenchmark to a realistic end-to-end path. If variability exceeds the observed difference, report no measurable difference or inconclusive rather than selecting a winner.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
