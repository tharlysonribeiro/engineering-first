# engineering-first

[![Codex](https://img.shields.io/badge/Codex-172B25?style=flat-square&logo=openai&logoColor=white)](https://developers.openai.com/codex/)
[![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)](https://code.claude.com/docs/)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-384B5C?style=flat-square)](https://agentskills.io/)
[![APM](https://img.shields.io/badge/APM-2563A5?style=flat-square)](https://microsoft.github.io/apm/)
[![MIT License](https://img.shields.io/badge/License-MIT-555555?style=flat-square)](https://opensource.org/license/mit)

A portable engineering harness for coding agents.

engineering-first helps agents understand an existing codebase, make design decisions, implement within the authorized scope and verify observable results. It is inspired by Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), adapted for Claude Code and Codex.

## Engineering approach

The harness is guided by five practices:

- **Codebase Conformance:** compare a change against current code, tests, contracts and architectural evidence. A nearby example can be legacy.
- **Reuse Before Create:** use an appropriate existing capability, adapt it when coherent, and create a new one when reuse would be worse.
- **Adaptive Engineering:** match investigation, design, review and verification to the task's risk, uncertainty and scope.
- **Cross-Harness Compatibility:** use shared skills with the native capabilities of Codex and Claude Code.
- **Measured Effectiveness:** evaluate the harness through controlled, reproducible comparisons.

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

APM must already be installed. Git access to the repository is required; authenticate with your Git provider if needed. For selective installation, include the `engineering-first` skill to use the mode and its resources.

## Usage

### Claude Code

Activate the mode with your task:

```text
/engineering-first:engineering-first Review this change for regressions
```

### Codex

Type `$` and select `engineering-first:engineering-first` from the skills picker, then enter your task and submit it. Selecting the skill activates the mode.

### During a session

Activate the mode once, then continue working normally. The agent selects relevant principles, playbooks and skills as your activity changes. Tell the agent when you no longer want to use the mode.

### Specialized skills

Use a specialized skill independently when you need a particular capability. For example, select `engineering-first:verify` from the Codex skills picker or invoke `/engineering-first:verify` in Claude Code.

### Session continuity

The mode depends on the agent's retained context. If it is lost, including after context compaction, activate it again.

## Capabilities

- **Understand and design:** `codebase-exploration`, `codebase-conformance`, `investigate`, `architect`, `design-exploration`, `impact-analysis`.
- **Review and communicate:** `code-review`, `adversarial-review`, `comment-review`, `writing-quality`, `benchmark-review`.
- **Verify:** `verify`, `create-verification-harness`, `maintain-verification-harness`.
- **Learn and evaluate:** `reflect`, `structural-correction`, `prevent-regression`, `instruction-audit`, `harness-eval`.

The Engineering Mode combines 31 principles, 21 playbooks, 20 skills, and 8 delegation roles, progressively applying them according to the task's context, complexity, and risk.

## Compatibility

engineering-first is designed for Codex and Claude Code, with installation through native plugins and APM.

It uses shared skills, contextual instructions, and native agent delegation without requiring hooks, custom runtimes, or additional services.

Codex integration has been tested. Claude Code and APM support follow their documented integration mechanisms but have not yet been validated in practice.

For development requirements and validation details, see [DEVELOPING.md](DEVELOPING.md).

## Credits and License

engineering-first is inspired by Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), with additional inspiration from:

- [Andrej Karpathy's coding agent guidelines](https://x.com/karpathy/status/2015883857489522876)
- [Andrej Karpathy Skills](https://github.com/multica-ai/andrej-karpathy-skills)
- [Cursor Team Kit](https://github.com/cursor/plugins/tree/main/cursor-team-kit)

See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES) for licensing and attribution details.
