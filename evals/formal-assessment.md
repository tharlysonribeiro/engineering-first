# Formal verification integration assessment

Formal verification remains a candidate. The pstack generator chooses a property, connects its model or verifier to named code, demonstrates that a deliberately broken variant fails, and reports assumptions and bounds. Its maintenance workflow checks whether the model still describes changed code and distinguishes model drift from a product defect.

The pstack `statechart` implementation supports TLA+/TLC and Lean proof outputs. Its TLA+ pipeline walks a state graph and emits Mermaid, reports and checker output; the Lean pipeline analyzes theorem dependencies, proof trees, trust and unresolved goals. Its documentation calls for a compatible Node, Bun or Deno runtime, Java and TLC for TLA+, and a pinned Lean toolchain for Lean. A first run can install dependencies and may require network access. Output belongs in a separate scratch directory.

A no-argument invocation from a temporary directory reached the CLI and returned its documented usage error (exit 2) under Node 26.14.0. Java was present; `mise`, `bun` and `lean` were not on PATH. No TLA+ model, Lean proof, generated chart or tool installation was executed. This establishes only that the CLI launches and parses the missing-argument case. It does not establish formal-verification compatibility or correctness.

Before integrating, run representative passing and failing models in an isolated environment; test the stated bounds, source correspondence, failure detection, installation behavior, cleanup, licensing and host packaging. Keep these capabilities optional until the results support their documented scope.
