---
name: create-verification-harness
description: Create a reusable project-local harness that starts, drives and observes the actual software.
license: MIT
---

# Create Verification Harness

Create a harness only when authorized. Inspect the repository before asking for information: identify public surfaces, startup commands, dependencies, auth, test data, existing tools, isolation and observable side effects. Prefer the project's existing tools. Do not require a specific language or vendor.

A valid harness documents its target and prerequisites; **Launch** to usable readiness; a read-only **Doctor** for identity, version, health and authentication; **Drive** through real public actions; **Observe** results and side effects; **Evidence** capture; and **Cleanup** of owned resources. Document helper commands and dependencies. Describe journeys with prerequisites, actions and expected results inline for a small harness; use an indexed feature map when the surface warrants it. Both forms are valid and must state coverage.

Check ports, profiles, credentials and data ownership. If concurrent runs cannot be isolated, serialize or stop instead of driving another person's instance. Use actual selectors and public interfaces, not direct state mutation or test-only endpoints as substitutes. Verify what a dry run really skips. After surprising behavior, run Doctor again or reset an owned target. Preserve evidence after cleanup; if a stand-in replaces the target, report the differences and unverified target steps.

Prove the instructions as a fresh reader: launch, doctor, drive a documented journey, capture evidence, clean up and confirm evidence survives. Clean up failed attempts too. A harness not exercised is a draft. Distinguish product defects from harness defects and report blocked prerequisites.

Inspired by Lauren Tan’s pstack. See [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
