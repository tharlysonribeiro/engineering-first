# Fix the fault behind the symptom

Reproduce the failure on the relevant surface when practical. Trace callers and state, test competing hypotheses, and establish the first wrong decision. If fixes share a failed assumption, test that assumption. Fix the cause in scope, rerun the original path and a focused regression check. Explain unavailable reproduction.


Identify the expected and broken states at their point of divergence. Reproduce on the matching surface; when unavailable, name the missing prerequisite and use the closest check without claiming a repro. Compare competing causes with discriminating observations or authorized instrumentation. Confirm the mechanism before editing. Capture a focused failing regression when practical, then run it and the original path after the fix. A wrong-surface check or inconclusive result is not a pass.
