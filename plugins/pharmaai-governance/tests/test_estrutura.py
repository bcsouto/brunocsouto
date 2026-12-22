# SPDX-License-Identifier: MIT
import json
import re
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
ALLOWED = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
NAME = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
LINK = re.compile(
    r'\]\(([^)#:]+\.(?:md|json))\)'
    r'|`((?:\.\./)+[^`\s]+\.(?:md|json))`'
    r'|`((?:references|assets|schemas|scripts)/[^`\s<>]+\.(?:md|json|py))`'
)
AUTHOR = 'Bruno Corrêa Souto · in/brunocsouto'
SKILL_GRADER = re.compile(r'^---\ntype: tool_used\ntool: Skill\n', re.M)


def frontmatter(text):
    m = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if not m:
        raise AssertionError('frontmatter ausente')
    data = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(': ')
        if not sep:
            raise AssertionError('linha inválida: ' + line)
        data[key] = value
    return data


def manifest():
    return json.loads((ROOT / '.claude-plugin/plugin.json').read_text(encoding='utf-8'))


class Estrutura(unittest.TestCase):
    def test_manifesto(self):
        m = manifest()
        self.assertRegex(m['name'], NAME)
        for key in ('version', 'description', 'author'):
            self.assertIn(key, m)
        self.assertEqual(m['author']['name'], AUTHOR)
        self.assertNotIn('email', m['author'])
        self.assertFalse((ROOT / 'plugin.json').exists())
        self.assertFalse((ROOT / '.codex-plugin').exists())
        self.assertFalse((ROOT / 'bin').exists())
        self.assertFalse((ROOT / 'references').exists())
        self.assertFalse((ROOT / 'templates').exists())
        self.assertEqual(m['license'], 'MIT AND CC-BY-NC-ND-4.0')
        self.assertTrue((ROOT / m['icon']).is_file())
        for path in ('LICENSE', 'LICENSES/MIT.txt', 'LICENSES/CC-BY-NC-ND-4.0.txt'):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_versao_coerente(self):
        version = manifest()['version']
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        changelog = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
        self.assertIn('# PharmaAI Governance ' + version + '\n', readme)
        self.assertIn('Versões: plugin ' + version + '.', readme)
        self.assertIn('## ' + version + ',', changelog)

    def test_autoria(self):
        for name in ('README.md', 'NOTICE.md'):
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('Autor: ' + AUTHOR, text, name)
            self.assertNotIn('· /in/', text, name)

    def test_evals(self):
        cases = sorted(d for d in (ROOT / 'evals').iterdir() if d.is_dir())
        self.assertEqual(len(cases), 29)
        for d in cases:
            self.assertRegex(d.name, NAME)
            self.assertTrue((d / 'prompt.md').read_text(encoding='utf-8').startswith('---\n'))
            case = (d / 'case.yaml').read_text(encoding='utf-8')
            self.assertIn('schema_version: "1.1"', case)
            self.assertIn('name: ' + d.name + '\n', case)
            graders = sorted((d / 'graders').glob('*.md'))
            self.assertGreaterEqual(len(graders), 2, d)
            texts = [g.read_text(encoding='utf-8') for g in graders]
            for t in texts:
                self.assertRegex(t, r'\A---\ntype: (llm|tool_used|regex)\n')
            self.assertTrue(any(SKILL_GRADER.match(t) for t in texts), d)
            self.assertTrue(any(t.startswith('---\ntype: llm\n') for t in texts), d)
        self.assertFalse((ROOT / 'evals/cenarios.json').exists())
        self.assertFalse((ROOT / 'evals/evals.json').exists())

    def test_skills(self):
        skills = sorted(SKILLS.glob('*/SKILL.md'))
        self.assertEqual(len(skills), 7)
        for s in skills:
            text = s.read_text(encoding='utf-8')
            fm = frontmatter(text)
            self.assertLessEqual(set(fm), ALLOWED, s)
            self.assertEqual(fm['name'], s.parent.name)
            self.assertRegex(fm['name'], NAME)
            self.assertNotRegex(fm['name'], 'claude|anthropic')
            self.assertTrue(0 < len(fm['description']) <= 1024, s)
            self.assertNotRegex(fm['description'], '[<>]')
            self.assertLess(len(text.splitlines()), 500, s)
            self.assertFalse((s.parent / 'agents').exists(), s)
            self.assertTrue((s.parent / 'references/NUCLEO.md').is_file(), s)

    def test_links_dentro_da_propria_skill(self):
        for skill in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
            base_skill = skill.resolve()
            for md in skill.rglob('*.md'):
                for m in LINK.finditer(md.read_text(encoding='utf-8')):
                    rel = next(g for g in m.groups() if g)
                    base = md.parent
                    if md.name != 'SKILL.md' and rel.startswith(('references/', 'assets/', 'schemas/', 'scripts/')):
                        base = skill
                    alvo = (base / rel).resolve()
                    self.assertTrue(alvo.exists(), f'{md}: {rel}')
                    self.assertTrue(alvo.is_relative_to(base_skill), f'{md}: {rel} sai da skill')

    def test_copias_comuns_identicas(self):
        copias = defaultdict(set)
        for pasta in ('references', 'assets'):
            for arquivo in SKILLS.glob(f'*/{pasta}/*.md'):
                copias[(pasta, arquivo.name)].add(arquivo.read_bytes())
        for chave, conteudos in copias.items():
            self.assertEqual(len(conteudos), 1, f'cópias divergentes: {chave}')

    def test_texto(self):
        for f in ROOT.rglob('*'):
            if f.is_file() and f.suffix in {'.md', '.json'} and 'third-party' not in f.parts:
                t = f.read_text(encoding='utf-8')
                self.assertNotIn('—', t, f)
                self.assertNotIn('–', t, f)
                self.assertFalse(any(line != line.rstrip() for line in t.splitlines()), f)


if __name__ == '__main__':
    unittest.main()
