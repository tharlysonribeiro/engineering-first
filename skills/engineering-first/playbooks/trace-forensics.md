# Diagnose from a recorded artifact

Identify artifact source, versions and capture conditions. Reduce or query the trace, map salient frames and transitions to source, and compare captures if available. A hypothesis unsupported by the artifact stays a hypothesis.


For a large capture, first convert it to a queryable form and narrow to time-consuming frames, retained objects or blocked threads. Map the relevant frame to source using the artifact’s symbols; no source mapping means attribution remains unresolved. Compare paired captures where available. Never infer the behavior of an uncaptured run from the trace alone.
