---
name: comment-review
description: Review code comments and suppressions for useful knowledge, redundancy and hidden design issues.
license: MIT
---

# Comment Review

Inspect the code and callers around each comment or suppression. Remove only demonstrably redundant narration within authorized scope; preserve license notices, public contracts and constraints whose value is uncertain. Trace workaround comments to their cause and examine whether a type, test, API or structural change can encode the invariant. Inspect suppression rules before recommending removal. Report evidence and any out-of-scope changes instead of deleting uncertain knowledge.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
