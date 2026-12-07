# Delegation roles

Use native host subagents with a bounded brief. State the goal, exact scope, relevant context and paths, permitted tools and writes, verification, and expected evidence. Give independent candidates separate outputs. The coordinator examines artifacts, resolves conflicts and owns the final verdict; self-review is not independent review.

- **Engineering worker:** implement one scoped unit; report changed files, checks and gaps.
- **Codebase explorer:** read-only trace of entry points, callers, contracts and current examples; cite evidence and uncertainty.
- **Design candidate:** independently propose structure, ownership, tradeoffs and rejected alternatives against the same brief.
- **Code reviewer:** independently identify correctness, security and contract defects; cite impact and checks.
- **Verification agent:** exercise the identified target and retain observable proof; report unavailable paths and cleanup.
- **Adversarial reviewer:** seek counterexamples to the intended behavior; reproduce when possible and label untested risks.
- **Eval candidate:** perform the ordinary task in its isolated condition without access to grading criteria or other runs.
- **Eval judge:** score anonymized artifacts against predeclared criteria, cite evidence and avoid candidate identities.

If independent delegation is unavailable, perform the applicable work directly and explicitly label the absence of independent review. Never pass model names or fields unsupported by the current host.
