# SPDX-License-Identifier: MIT
import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/auditar-evidencias'
SCRIPT = SKILL / 'scripts/validate_dossier.py'


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def changed(base, path, value):
    data = copy.deepcopy(base)
    node = data
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return data


v = load_module('pharma', SCRIPT)
BASE = read(SKILL / 'assets/dossie-ficticio.json')
TEXTS = read(SKILL / 'assets/textos-ficticios.json')
LEGACY = read(ROOT / 'tests/fixtures/legacy-1.0.0.json')


def revision():
    data = copy.deepcopy(BASE)
    data.update(
        versao_dossie='2',
        revisao_anterior={
            'localizacao': 'arquivo:anterior.json',
            'versao_dossie': '1',
            'material_id': 'material-ficticio',
            'versao_material': None,
            'sha256_arquivo': None,
        },
        mudancas=[{
            'afirmacao_id': 'a1',
            'tipo': 'alterada',
            'estado_anterior': 'SUSTENTADA',
            'estado_atual': 'SUSTENTADA',
            'motivo': 'Condição explicitada sem mudar o estado de suporte.',
            'evidencia_ids': ['e1'],
        }],
    )
    return data


def revision_with_change():
    data = revision()
    data['afirmacoes'][0]['texto'] += ' Condição adicional.'
    return data


def run_cli(*args):
    return subprocess.run([sys.executable, '-I', str(SCRIPT), *map(str, args)], capture_output=True, encoding='utf-8')


class DossierTests(unittest.TestCase):
    def test_json_profundo(self):
        with tempfile.TemporaryDirectory() as tmp:
            arquivo = Path(tmp) / 'profundo.json'
            arquivo.write_text('[' * 100000, encoding='utf-8')
            proc = run_cli(arquivo)
            self.assertEqual(proc.returncode, 2)
            self.assertFalse(json.loads(proc.stdout)['valido'])
            self.assertNotIn('Traceback', proc.stderr)

    def test_examples(self):
        self.assertTrue(v.validate(BASE, TEXTS)['valido'])
        self.assertTrue(v.validate(LEGACY, TEXTS)['valido'])

    def test_quebra_de_linha_no_id(self):
        data = copy.deepcopy(BASE)
        old = data['fontes'][0]['id']
        data['fontes'][0]['id'] = old + '\n'
        for ev in data['evidencias']:
            if ev['fonte_id'] == old:
                ev['fonte_id'] = old + '\n'
        result = v.validate(data)
        self.assertFalse(result['valido'])
        self.assertTrue(any('padrão inválido' in e for e in result['erros']))

    def test_quebra_de_linha_no_hash(self):
        data = changed(BASE, ['material_auditado', 'sha256_arquivo'], 'a' * 64 + '\n')
        self.assertFalse(v.validate(data)['valido'])

    def test_quebra_de_linha_no_formato_antigo(self):
        data = copy.deepcopy(LEGACY)
        old = data['fontes'][0]['id']
        data['fontes'][0]['id'] = old + '\n'
        for ev in data['evidencias']:
            if ev['fonte_id'] == old:
                ev['fonte_id'] = old + '\n'
        result = v.validate(data)
        self.assertFalse(result['valido'])
        self.assertTrue(any('padrão inválido' in e for e in result['erros']))

    def test_revision(self):
        self.assertTrue(v.validate(revision(), TEXTS)['valido'])

    def test_revision_requires_previous(self):
        self.assertFalse(v.validate(changed(revision(), ['revisao_anterior'], None))['valido'])

    def test_revision_distinct(self):
        self.assertFalse(v.validate(changed(revision(), ['versao_dossie'], '1'))['valido'])

    def test_revision_state(self):
        self.assertFalse(v.validate(changed(revision(), ['mudancas', 0, 'estado_atual'], 'CONTRADITA'))['valido'])

    def test_revision_evidence(self):
        self.assertFalse(v.validate(changed(revision(), ['mudancas', 0, 'evidencia_ids'], ['missing']))['valido'])

    def test_removed_claim(self):
        data = revision()
        data['mudancas'] = [{
            'afirmacao_id': 'removed',
            'tipo': 'removida',
            'estado_anterior': 'NAO_VERIFICADA',
            'estado_atual': None,
            'motivo': 'Fora do escopo da nova versão.',
            'evidencia_ids': [],
        }]
        self.assertTrue(v.validate(data)['valido'])
        data['mudancas'][0]['afirmacao_id'] = 'a1'
        self.assertFalse(v.validate(data)['valido'])

    def test_added_claim(self):
        data = revision()
        data['mudancas'][0].update(tipo='incluida', estado_anterior=None)
        self.assertTrue(v.validate(data)['valido'])
        data['mudancas'][0]['estado_anterior'] = 'SUSTENTADA'
        self.assertFalse(v.validate(data)['valido'])

    def test_material_required(self):
        data = copy.deepcopy(BASE)
        del data['material_auditado']
        self.assertFalse(v.validate(data)['valido'])

    def test_unknown_material_metadata(self):
        self.assertTrue(v.validate(BASE)['valido'])

    def test_material_hash_format(self):
        self.assertFalse(v.validate(changed(BASE, ['material_auditado', 'sha256_arquivo'], 'x' * 64))['valido'])

    def test_source_hash(self):
        data = copy.deepcopy(BASE)
        data['fontes'][0]['sha256_texto'] = hashlib.sha256(TEXTS['f1'].encode()).hexdigest()
        self.assertTrue(v.validate(data, TEXTS)['valido'])
        data['fontes'][0]['sha256_texto'] = '0' * 64
        self.assertFalse(v.validate(data, TEXTS)['valido'])

    def test_quote_mismatch(self):
        data = changed(BASE, ['evidencias', 0, 'trecho'], 'Trecho inexistente.')
        self.assertFalse(v.validate(data, TEXTS)['valido'])

    def test_unknown_evidence(self):
        data = changed(BASE, ['afirmacoes', 0, 'evidencias', 0, 'evidencia_id'], 'missing')
        self.assertFalse(v.validate(data)['valido'])

    def test_closed_current(self):
        self.assertFalse(v.validate(changed(BASE, ['afirmacoes', 0, 'verificacao_atual'], True))['valido'])

    def test_current_open(self):
        data = copy.deepcopy(BASE)
        data['escopo']['universo'] = 'aberto'
        data['fontes'][0].update(origem='web', temporalidade='consulta_atual')
        data['afirmacoes'][0]['verificacao_atual'] = True
        self.assertTrue(v.validate(data)['valido'])

    def test_invalid_time_and_unicode(self):
        self.assertFalse(v.validate(changed(BASE, ['escopo', 'data_consulta'], '2026-10-03T12:00:00+00:99'))['valido'])
        self.assertFalse(v.validate(changed(BASE, ['titulo'], chr(0xd800)))['valido'])

    def test_cli(self):
        proc = run_cli(SKILL / 'assets/dossie-ficticio.json', '--texts', SKILL / 'assets/textos-ficticios.json')
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_previous_real_change(self):
        self.assertTrue(v.validate(revision_with_change(), TEXTS, BASE)['valido'])

    def test_previous_omitted_change(self):
        data = revision_with_change()
        data['mudancas'] = []
        self.assertFalse(v.validate(data, TEXTS, BASE)['valido'])

    def test_previous_invented_change(self):
        self.assertFalse(v.validate(revision(), TEXTS, BASE)['valido'])

    def test_previous_wrong_identity(self):
        data = revision_with_change()
        data['revisao_anterior']['material_id'] = 'wrong'
        self.assertFalse(v.validate(data, TEXTS, BASE)['valido'])

    def test_previous_wrong_state(self):
        data = revision_with_change()
        data['mudancas'][0]['estado_anterior'] = 'CONTRADITA'
        self.assertFalse(v.validate(data, TEXTS, BASE)['valido'])

    def test_previous_file_hash(self):
        data = revision_with_change()
        data['revisao_anterior']['sha256_arquivo'] = '1' * 64
        self.assertFalse(v.validate(data, TEXTS, BASE, '0' * 64)['valido'])
        self.assertTrue(v.validate(data, TEXTS, BASE, '1' * 64)['valido'])

    def test_previous_evidence_changed(self):
        data = revision()
        data['evidencias'][0]['localizador'] += ' (detalhe)'
        self.assertTrue(v.validate(data, TEXTS, BASE)['valido'])

    def test_previous_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            atual = Path(tmp) / 'atual.json'
            atual.write_text(json.dumps(revision_with_change()), encoding='utf-8')
            proc = run_cli(atual, '--previous', SKILL / 'assets/dossie-ficticio.json')
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == '__main__':
    unittest.main()
