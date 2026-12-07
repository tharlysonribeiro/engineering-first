# Development

Skills are in `skills/<name>/SKILL.md`. The explicit mode owns its progressive principles and playbooks so a selective installation can include them. The mode supplies role briefs to native host subagents; there are no host-specific agent copies. No startup hook activates the mode.

For Codex App Server clients, use `skills/list` to obtain the mode skill name and path, then include a structured `skill` input item alongside the task in `turn/start`. Plain text alone does not guarantee activation.

Run structural checks with Python 3 and PyYAML:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The tests verify validation of a copied package outside the checkout and demonstrate that missing routing resources and unwanted hooks fail. These checks do not prove host discovery, activation, delegation, installed APM behavior or an improvement in agent outcomes. The main skill uses Claude’s `disable-model-invocation` extension, which a strict Agent Skills-only validator may reject; its Codex policy is configured separately. Exercise those separately in the relevant host and report exact versions and results.

When changing a skill, inspect triggers, scope, resource paths and host metadata. Use `harness-eval` for meaningful behavioral experiments and `evals/scenarios.md` for candidate cases. Preserve the pstack license notice for adapted materials. Each independently installable adapted skill carries its MIT notice because selective APM installs copy the skill directory. Do not automatically commit or publish changes.
