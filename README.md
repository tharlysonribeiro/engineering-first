# Engineering First

A portable engineering harness for coding agents.

Engineering First helps agents understand an existing codebase, make design decisions, implement within the authorized scope and verify observable results. It is inspired by Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), adapted for Claude Code and Codex.

## Engineering approach

The harness brings five practices into its routing and workflows:

- **Codebase Conformance:** compare a change against current code, tests, contracts and architectural evidence. A nearby example can be legacy.
- **Reuse Before Create:** use an appropriate existing capability, adapt it when coherent, and create a new one when reuse would be worse.
- **Adaptive Engineering:** match investigation, design, review and verification to the task's risk, uncertainty and scope.
- **Cross-Harness Compatibility:** share skill content and use each host’s native subagents with contextual briefs. Host behavior must be verified independently.
- **Measured Effectiveness:** evaluate the same agent with and without Engineering First using controlled, reproducible tasks. The repository does not claim an unevaluated improvement.

## Install

### Claude Code plugin

```text
/plugin marketplace add tharlysonribeiro/engineering-first
/plugin install engineering-first@engineering-first
```

### Codex plugin

```bash
codex plugin marketplace add tharlysonribeiro/engineering-first
codex plugin add engineering-first@engineering-first
```

### APM skills

```bash
apm install tharlysonribeiro/engineering-first#master --target agent-skills
```

APM must already be installed. Git access to the repository is required; authenticate with your Git provider if required. The `agent-skills` target distributes skills. Delegation uses native host subagents and the role briefs bundled with the main skill. Select the `engineering-first` skill when using selective installation; its principles and playbooks are inside its own directory.

A local Codex marketplace installation was exercised in an isolated Codex home. Remote installation, Claude Code and APM installation have not been tested here. See [development](DEVELOPING.md) for checks and limitations.

## Activate

In Claude Code, invoke `/engineering-first:engineering-first`. In Codex, type `$` and select `engineering-first:engineering-first` from the skills picker, then submit the task. Select the skill once at the start of the session; continue with subsequent tasks in the same session. Tell the agent when you no longer want the mode. Installing the package does not activate it or install a SessionStart hook.

Selecting the skill attaches its identity and path. A literal `$engineering-first` sent as plain text, including through `codex exec`, is not evidence of activation: the earlier pilot used specialized skills without loading the mode. For App Server clients, obtain the exact name and path from `skills/list` and include a `skill` input item in `turn/start` alongside the task text. The name discovered for the plugin was `engineering-first:engineering-first`; other installation methods may expose a different name.

To use a specialized skill independently, select it from the Codex skills picker (for example, `engineering-first:verify`) or invoke it in Claude Code. Its availability and model-directed discovery are separate from mode activation.

The mode routes each activity to relevant playbooks, principles and skills progressively. Routing and continuity are model-directed, not deterministic guarantees. A local Codex test observed different playbooks loaded across two turns without a second activation. It did not establish reliable continuity in long sessions or after context compaction; no automatic recovery hook is provided. If the mode is lost, select it again.

## Capabilities

- **Understand and design:** `codebase-exploration`, `codebase-conformance`, `investigate`, `architect`, `design-exploration`, `impact-analysis`.
- **Review and communicate:** `code-review`, `adversarial-review`, `comment-review`, `writing-quality`, `benchmark-review`.
- **Verify:** `verify`, `create-verification-harness`, `maintain-verification-harness`.
- **Learn and evaluate:** `reflect`, `structural-correction`, `prevent-regression`, `instruction-audit`, `harness-eval`.

The mode holds 31 individual principles and 21 playbooks. It discovers project-specific context as needed instead of producing a persistent project inventory. The project remains the source of its code, contracts, tests and conventions.

A verification harness can document how to launch, check, drive and observe the actual product, capture evidence and clean up owned resources. Creating one requires authorization. Maintenance distinguishes documentation drift, a harness gap, a product defect and an unavailable prerequisite.

Reflection proposes durable lessons; structural correction addresses demonstrated recurring errors; regression prevention can protect a single confirmed behavior. These capabilities do not authorize changes outside the task. `harness-eval` is optional and compares the same coding agent with and without Engineering First. [Scenarios](evals/scenarios.md) define proposed tests, not measured outcomes.

## Host integration and limitations

The eight delegation roles are contextual briefs in `skills/engineering-first/references/delegation.md`, passed to native subagents when available. No custom agent definitions or adapter installation is required. Delegation depends on the host and its permissions; a sequential fallback is not independent review. No hooks are installed.

Formal verification and `statechart` remain candidates, not supported capabilities; see the [technical assessment](evals/formal-assessment.md). Codex CLI 0.172.0 installed the plugin from a local marketplace, read the installed mode in a diagnostic session and spawned a native Luna subagent in a non-ephemeral session. A separate [paired pilot](evals/pilot.md) did not show the mode file being read, so routing adherence and comparative effectiveness remain unverified. Claude Code behavior is based on documentation, not a local run. Python 3 and PyYAML are required only for the development validator, not for instruction-only skills.

## Credits and license

The principles and workflows draw substantially on Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack). Adapted pstack material remains under its [MIT notice](THIRD_PARTY_NOTICES). Each independently installable adapted skill includes the same notice because selective APM installs copy the selected skill directory. The repository's own material is covered by [LICENSE](LICENSE). Earlier agent-stack skills also drew on [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876), [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) and the [Cursor Team Kit](https://github.com/cursor/plugins/tree/main/cursor-team-kit).
