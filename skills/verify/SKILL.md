---
name: verify
description: Verify a change or behavior on an appropriate real surface and report evidence.
license: MIT
---

# Verify

Identify the observable contract and affected risks before choosing checks. Look for project-provided tests and verification harnesses. Confirm the target instance and prerequisites, drive the real user or public interface where feasible, observe outcomes and side effects, and capture reproducible evidence. For a bug, repeat the original reproduction where possible; for refactoring, compare the pinned contract. Classify verified, partially verified, unverified and blocked results; distinguish product defects from harness failures. Clean up only resources started by this run. Never claim a test or runtime path was exercised when it was not.


A project-local harness may describe journeys inline or in a separate feature map. Confirm its documented target, prerequisites and coverage before using it. Check the actual side effects of test or dry-run modes; do not assume a mock or internal state setter proves the public path. If an unexpected result makes the target state uncertain, run its health check again or reset an owned instance. If isolation or required access is unavailable, stop that check and report the concrete limit. Keep the evidence after cleaning up only resources created by this run.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
