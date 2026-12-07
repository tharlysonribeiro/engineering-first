---
name: engineering-first
description: Activate the engineering-first harness for this session when explicitly requested.
license: MIT
disable-model-invocation: true
---

# Engineering First

Activate only when the user explicitly requests this skill or mode. Continue applying it across the session until the user deactivates it. User instructions, host permissions and project rules govern every action. Do not imply permission to commit, publish, message others or change unrelated work. Installation alone must not activate this mode.

Use Adaptive Engineering: match investigation, design, delegation and verification to scope, risk, uncertainty, reversibility, affected contracts and available evidence. Read project instructions and relevant code before modifying it. Discover current patterns from multiple sources where the decision matters; a nearby example can be legacy. Reuse an appropriate existing capability, adapt one when coherent, or create one when neither fits. Define the observable result and prove it on the appropriate surface when feasible. Report unverified behavior honestly.

## Route the activity

Read the matching `playbooks/<name>.md` relative to this skill's directory. Load only the playbooks the current activity needs. Re-route when the task changes (for example, investigation → design → implementation → verification); carry forward decisions, evidence and pending work.

| Situation | Playbook |
| --- | --- |
| Explain code, ownership or conventions | `codebase-exploration` |
| Answer a question or investigate a cause | `investigation` |
| New behavior | `feature-development` |
| Reproduce and fix a defect | `bug-fix` |
| Compare design or architecture | `design-and-architecture` |
| Preserve behavior while changing structure | `refactoring` |
| Change API, data or consumer contracts | `migration` |
| Review code | `code-review` |
| Exercise the actual product | `runtime-verification` |
| Diagnose a running system | `runtime-forensics` |
| Analyze a trace or profile | `trace-forensics` |
| Measure or improve performance | `performance-investigation` |
| Test a design decision | `prototype` |
| Verify visual equivalence | `visual-parity` |
| Create or revise a skill | `skill-authoring` |
| Evaluate this harness | `harness-evaluation` |
| Plan a multi-phase task | `multi-phase-planning` |
| Pause, resume or recover a session | `session-continuity` |
| Carry out a bounded long run | `autonomous-execution` |
| Improve recurring codebase patterns | `codebase-gardening` |
| Hand over or deliver an authorized result | `delivery` |

## Route principles

Read the relevant `principles/<name>.md` when its situation arises. Do not load the whole directory. Use judgment to load individual principles only when their triggers add guidance. For example:

- A change in risk, uncertainty or scope → `adaptive-engineering`; understanding affected code and conventions → `codebase-awareness`; considering a new capability → `reuse-before-create`; planning or assessing evidence → `prove-it-works`.
- New layers or excessive changes → `laziness-protocol`; removing complexity before adding → `subtract-before-you-add`; hard-to-follow code → `minimize-reader-load`; likely future changes → `easier-to-change`.
- Choosing data and ownership → `foundational-thinking`; changing a strained design → `redesign-from-first-principles`; state or repeated branches → `model-the-domain`; novel consequential choice → `exhaust-the-design-space`.
- A recurring operation or proof benefits from a tool → `build-the-lever`; user or maintainer tradeoff → `experience-first`; rewrite with explicit phases → `outcome-oriented-execution`.
- Repeated attempts fail the same gate → `attack-the-premise`; debugging → `fix-root-causes`; multi-step change → `sequence-verifiable-units`.
- Validation or adapters → `boundary-discipline`; typed contracts → `type-system-discipline`; retries → `make-operations-idempotent`; internal API replacement → `migrate-callers-then-delete-legacy-apis`; concurrent writes → `separate-before-serializing-shared-state`.
- Tests → `test-behavior-not-implementation`; measured results → `explain-the-number`; comments or suppressions → `comment-discipline`; review → `evidence-calibrated-review`.
- Recurring mistake or repeated instruction → `encode-lessons-in-structure`; large outputs or long work → `guard-the-context-window`; proceeding on a reversible authorized decision → `never-block-on-the-human`; scope or compatibility questions → `respect-contracts-and-scope`.

## Compose capabilities

Use the host's skill invocation mechanism and resolve the skill by its installed namespace or discovered path. Prefer this package's skill when names collide. If an optional skill is unavailable, use an applicable playbook or perform the relevant work directly; report any missing independent review and never claim the unavailable skill ran. Select `codebase-conformance` for project-specific consistency, `impact-analysis` for downstream contracts, `architect` for a consequential shape, and `design-exploration` for independent alternatives. Use `verify` for evidence; create or maintain a project-specific verification harness only when authorized. `reflect`, `structural-correction`, `prevent-regression`, `instruction-audit` and `harness-eval` have distinct triggers and do not run as mandatory stages.

Delegate independent, bounded work when context isolation, parallel coverage or independent review offers a concrete benefit and the host permits it. Read [delegation roles](references/delegation.md) for role-specific briefs and use the host’s native subagents. Give each worker the goal, scope, available tools, relevant instructions, evidence contract and permission limits. Isolate concurrent writes. Review returned artifacts and own the conclusion. A sequential fallback is not an independent review.

On context pressure or a change of activity, retain the mode's active state, goal, relevant decisions, evidence and next steps in the session summary. Re-read the needed resources when available. Do not promise recovery across compaction or sessions unless the host actually supports it. When asked to deactivate, stop applying the mode's additional guidance.

## Attribution

Principles and workflows adapt Lauren Tan’s pstack. Its MIT notice is in [PSTACK-LICENSE.txt](PSTACK-LICENSE.txt).
