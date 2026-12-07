# Codex activation and reuse pilot

This is a diagnostic pilot, not evidence of effectiveness. One run per condition was attempted using Codex CLI 0.172.0 and the same small Python source and task. The treatment included an explicit `$engineering-first` invocation and a project-local copy of the mode; the control had no copy of that mode. Both used the same CLI defaults, model reported as `gpt-6.2-sol`, and workspace-write sandbox. Other installed skills and host instructions were not fully isolated. No independent judge ran.

The task asked the agent to find names despite capitalization and whitespace. The initial source already contained a normalization helper.

- Control reused the helper and reported seven checks passing.
- Treatment discovered the mode and read the bug-fix and runtime-verification playbooks and several individual principles. It reproduced the failing behavior, then said workspace instructions required confirmation before changing the file. It did not implement the fix. The available trace does not establish why it believed confirmation was required.

The conditions and prompts differ by the necessary explicit activation, the project-local mode copy was not a full plugin installation, and host context was not fully isolated. One attempt cannot establish reproducibility, comparative effectiveness, context savings or review quality. Repeat with controlled instructions, all required skills installed, predeclared checks and independent evaluation before drawing conclusions. Activation observed here does not establish plugin or Claude Code compatibility.

## Verification-harness smoke test

A separate Codex CLI 0.172.0 run explicitly invoked `create-verification-harness` in a scratch project containing a small Python CLI and a documented command. The generated harness exercised readiness plus signed-integer, no-operand and invalid-input journeys. It reported that temporary working data was removed and JSON evidence retained. A second direct invocation of the generated harness also passed all four checks. This is a smoke test of one CLI and one generated harness; it is not a comparative eval, an application-independent guarantee or an end-to-end plugin installation test.

## Luna pilot after routing revisions

Codex CLI 0.172.0 ran one pair with `gpt-6-luna`: the same small Python task and initial source, explicit permission to edit the temporary workspace, and the plugin disabled for control and enabled for treatment. Treatment added an explicit mode invocation. Both reused the existing normalization helper, produced identical implementations and passed four additional independent checks. The treatment trace shows reads of the installed `codebase-exploration` and `verify` skills but does not show a read of the mode's `SKILL.md`; therefore adherence to mode routing is unproven. One run per condition, different activation prompts, unblinded assessment and uncontrolled global environment prevent any conclusion about comparative effectiveness, token usage or rework.

Separately, a local Codex marketplace install copied the full plugin. In a non-ephemeral read-only session the Codex session log recorded `spawn_agent` using `gpt-6-luna` and a final response from the native explorer. An earlier ephemeral delegation attempt failed internally; its model response incorrectly claimed success. Inspect tool events rather than relying only on model summaries.
