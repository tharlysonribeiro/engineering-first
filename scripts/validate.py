#!/usr/bin/env python3
"""Check the package's actual manifests, skill metadata and referenced resources."""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / 'skills'
MODE = SKILLS / 'engineering-first'
errors = []


def fail(message):
    errors.append(str(message))


def read_yaml(path):
    try:
        value = yaml.safe_load(path.read_text())
        if not isinstance(value, dict):
            raise ValueError('expected a mapping')
        return value
    except (OSError, ValueError, yaml.YAMLError) as exc:
        fail(f'{path}: {exc}')
        return {}


def frontmatter(path):
    try:
        text = path.read_text()
        parts = text.split('---\n', 2)
        if len(parts) != 3 or parts[0] != '':
            raise ValueError('missing or unclosed frontmatter')
        data = yaml.safe_load(parts[1])
        if not isinstance(data, dict):
            raise ValueError('frontmatter must be a mapping')
        return data, parts[2]
    except (OSError, ValueError, yaml.YAMLError) as exc:
        fail(f'{path}: {exc}')
        return {}, ''


def check_links(path, text):
    for link in re.findall(r'\]\(([^)]+)\)', text):
        target = link.split('#', 1)[0]
        if target and not re.match(r'^[a-z]+://', target) and not (path.parent / target).exists():
            fail(f'{path}: missing reference {target}')


for name in ('.claude-plugin/plugin.json', '.claude-plugin/marketplace.json', '.codex-plugin/plugin.json', '.agents/plugins/marketplace.json'):
    path = ROOT / name
    try:
        obj = json.loads(path.read_text())
        if obj.get('name') != 'engineering-first':
            fail(f'{path}: incorrect name')
        for field in ('skills', 'agents', 'hooks', 'mcpServers'):
            for value in ([obj[field]] if isinstance(obj.get(field), str) else obj.get(field, [])):
                if isinstance(value, str) and (not value.startswith('./') or not (ROOT / value).exists()):
                    fail(f'{path}: invalid {field} path {value}')
        for plugin in obj.get('plugins', []):
            source = plugin.get('source')
            source = source.get('path') if isinstance(source, dict) else source
            if source and source.startswith('./') and not (ROOT / source).exists():
                fail(f'{path}: invalid marketplace source {source}')
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        fail(f'{path}: {exc}')

apm = read_yaml(ROOT / 'apm.yml')
if apm.get('name') != 'engineering-first' or 'skills/**' not in apm.get('includes', []):
    fail('apm.yml: package identity or skills include missing')

skills = {p.name for p in SKILLS.iterdir() if p.is_dir()}
expected_skills = {
    'engineering-first', 'codebase-exploration', 'codebase-conformance', 'investigate',
    'architect', 'design-exploration', 'impact-analysis', 'code-review', 'adversarial-review',
    'comment-review', 'writing-quality', 'benchmark-review', 'verify',
    'create-verification-harness', 'maintain-verification-harness', 'reflect',
    'structural-correction', 'prevent-regression', 'instruction-audit', 'harness-eval',
}
if skills != expected_skills:
    fail(f'skills: unexpected or missing entries: {sorted(skills ^ expected_skills)}')
for name in skills:
    path = SKILLS / name / 'SKILL.md'
    data, body = frontmatter(path)
    if data.get('name') != name or not isinstance(data.get('description'), str) or not data['description'].strip():
        fail(f'{path}: invalid name or description')
    check_links(path, body)

mode, body = frontmatter(MODE / 'SKILL.md')
if mode.get('disable-model-invocation') is not True:
    fail('engineering-first: Claude explicit activation missing')
if read_yaml(MODE / 'agents/openai.yaml').get('policy', {}).get('allow_implicit_invocation') is not False:
    fail('engineering-first: Codex explicit activation missing')
for folder in ('principles', 'playbooks'):
    resources = {p.stem for p in (MODE / folder).glob('*.md')}
    # Routing entries use backticks, with the path pattern as the section boundary.
    section = body.split('## Route principles' if folder == 'playbooks' else '## Compose capabilities')[0]
    section = section.split('## Route the activity' if folder == 'playbooks' else '## Route principles')[-1]
    named = set(re.findall(r'`([a-z][a-z0-9-]+)`', section))
    if resources != named:
        fail(f'{folder}: missing or unlisted routes: {sorted(resources ^ named)}')

section = body.split('## Compose capabilities')[-1].split('## Attribution')[0]
for name in re.findall(r'`([a-z][a-z0-9-]+)`', section):
    if name not in skills:
        fail(f'engineering-first: missing composed skill {name}')
check_links(MODE / 'SKILL.md', body)
if (ROOT / 'hooks/hooks.json').exists():
    fail('unexpected automatic hook')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f'Validated {len(skills)} skills, routing, manifests and explicit activation.')
