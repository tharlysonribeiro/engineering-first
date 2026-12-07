---
name: maintain-verification-harness
description: Audit and maintain a project-local verification harness against source and real behavior.
license: MIT
---

# Maintain Verification Harness

Find the requested harness and establish the authorized coverage. A valid harness documents target identity, prerequisites, launch, health, real interaction, observable results, evidence and cleanup. Journeys can be inline or in a separate feature map. If an index exists, check for missing, duplicate and stale entries; otherwise inspect inline journeys rather than inventing a map. Missing or ambiguous coverage is a gap, not a passing audit.

Read the relevant source and compare each journey in scope with actual behavior. For a full audit exercise every documented journey; for a partial audit report exclusions. Check identity and health before each independent session and after unexpected behavior; reset or relaunch an owned instance when a healthy process hides a stuck interface. Serialize shared instances and data if isolation is unavailable, or stop with the concrete prerequisite. Preserve evidence through cleanup and clean up failed attempts.

Classify discrepancies as documentation drift, harness gap, product defect or blocked prerequisite. Fix only authorized harness files, re-drive any correction and never rewrite expectations to conceal a product defect. Report clean, changed or blocked with evidence and unverified coverage.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
