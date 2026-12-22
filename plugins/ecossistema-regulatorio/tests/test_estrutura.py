"""Confere a estrutura do plugin: manifesto, versões, limites da skill e referências citadas."""
# SPDX-License-Identifier: MIT
import json
import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILL = RAIZ / 'skills/assessoria-regulatoria'
AUTOR = 'Bruno Corrêa Souto · in/brunocsouto'


def ler(caminho):
    return caminho.read_text(encoding='utf-8')


class Estrutura(unittest.TestCase):
    def setUp(self):
        self.manifesto = json.loads(ler(RAIZ / '.claude-plugin/plugin.json'))
        self.skill = ler(SKILL / 'SKILL.md')
        self.base = ler(SKILL / 'references/base-regulatoria.md')

    def campo(self, nome):
        return re.search(rf'^\s*{nome}: "?(.*?)"?$', self.skill, re.M).group(1)

    def test_versao_unica(self):
        versao = self.manifesto['version']
        self.assertEqual(self.campo('version'), versao)
        self.assertIn(versao, ler(RAIZ / 'README.md').splitlines()[0])
        self.assertEqual(re.search(r'^## (\S+)', ler(RAIZ / 'CHANGELOG.md'), re.M).group(1), versao)

    def test_autoria(self):
        self.assertEqual(self.manifesto['author']['name'], AUTOR)
        self.assertEqual(self.campo('author'), AUTOR)
        for nome in ('README.md', 'LICENSE'):
            self.assertIn(AUTOR, ler(RAIZ / nome))

    def test_limites_da_skill(self):
        self.assertTrue(self.skill.startswith('---\n'))
        self.assertEqual(self.campo('name'), SKILL.name)
        self.assertRegex(SKILL.name, r'\A[a-z0-9-]{1,64}\Z')
        self.assertLessEqual(len(self.campo('description')), 1024)
        self.assertLess(len(self.skill.splitlines()), 500)

    def test_referencias_existem_e_sao_citadas(self):
        citadas = set(re.findall(r'`references/([\w-]+\.md)`', self.skill))
        self.assertEqual(citadas, {p.name for p in (SKILL / 'references').iterdir()})

    def test_versao_da_base_no_cabecalho_e_no_historico(self):
        versao = re.search(r'· v(\d+\.\d+\.\d+)', '\n'.join(self.base.splitlines()[:8])).group(1)
        self.assertEqual(re.findall(r'^\| (\d+\.\d+\.\d+) \|', self.base, re.M)[-1], versao)

    def test_sumario_e_secoes_citadas(self):
        titulos = set(re.findall(r'^#{2,3} (\d+(?:\.\d+)?)\.? ', self.base, re.M))
        sumario = set(re.findall(r'^\s*- (\d+(?:\.\d+)?)\. ', self.base, re.M))
        self.assertEqual(titulos, sumario)
        for nome in ('modos.md', 'exemplos.md'):
            for trecho in re.findall(r'seç(?:ão|ões) ([\d., e]+)', ler(SKILL / 'references' / nome)):
                for secao in re.findall(r'\d+(?:\.\d+)?', trecho):
                    self.assertIn(secao, titulos, nome)


if __name__ == '__main__':
    unittest.main()
