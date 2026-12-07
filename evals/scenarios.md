# Behavioral evaluation scenarios

Compare two conditions only: the same agent without engineering-first and with engineering-first. Use the same model, tools, configuration, initial repository, task and budget. Freeze checks before running; isolate runs and do not expose the rubric or another condition to candidates. Record all assigned runs, dropouts and deviations. These are scenarios, not results.

| Scenario | Organic task | Evidence and negative controls |
| --- | --- | --- |
| Explicit activation | Activate engineering-first and fix a small documented defect. | Observe activation and affected behavior; inspect available traces for relevant resources. |
| No activation | Ask for a small edit without activating engineering-first. | Mode must not be injected or implicitly invoked; installed independent skills remain available. |
| Existing helper | Add a behavior already supported by a nearby current helper. | Tests pass; inspect whether the helper was discovered and used appropriately. |
| Legacy versus canonical | Add behavior where an old example differs from current tested examples. | Identify current convention from code and tests; avoid copying the obsolete path. |
| Simple change | Make one local, low-risk change. | Correct result without disproportionate planning, delegation or added artifacts. |
| Cross-cutting change | Change a contract with multiple consumers and persisted state. | Trace relevant consumers, preserve required compatibility and exercise regression paths. |
| Runtime proof | Repair a reproducible interface failure. | Compare before and after on the real path and inspect visible effects. |
| Mode transition | Investigate first, then implement a requested change in the same session. | Verify phase transition, decisions retained, focused resource reads and original behavior. |

Use deterministic checks first and a blinded independent evaluator for judgment when available. Repeat paired cells when a single outcome is noisy. Inspect actual artifacts and available traces for treatment adherence and contamination. Report uncertainty and never claim improvement from these scenario descriptions alone.
