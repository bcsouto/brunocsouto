# SPDX-License-Identifier: MIT
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILL = RAIZ / "skills/consulta-oracular"
SCRIPT = SKILL / "scripts/tiragem.py"


def ambiente_isolado(home, **extras):
    """No Windows, a pasta do usuário vem de USERPROFILE e o Python e o bash precisam das variáveis do sistema."""
    if os.name == "nt":
        return {**os.environ, "HOME": home, "USERPROFILE": home, **extras}
    return {"HOME": home, "PATH": os.environ.get("PATH", ""), **extras}


def rodar(home, *args, entrada=None):
    ambiente = ambiente_isolado(home)
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), *args], input=entrada, capture_output=True, encoding="utf-8", env=ambiente)
    return r.returncode, json.loads(r.stdout)


class Integridade(unittest.TestCase):
    def test_hash_da_skill_confere_com_o_script(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        declarado = re.search(r"^H=([0-9a-f]{64})$", texto, re.M).group(1)
        self.assertEqual(declarado, hashlib.sha256(SCRIPT.read_bytes()).hexdigest())

    def test_versao_do_script_e_do_manifesto(self):
        versao = json.loads((RAIZ / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
        self.assertIn(f"Coiote Místico {versao}:", SCRIPT.read_text(encoding="utf-8"))

    def test_prompt_visual_no_motor_atual(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("`Agente desligado · Imagem · 3:2 · Nano Banana 3 · 2k · raciocínio Alto · x2`", texto)
        self.assertIn("Create a horizontal 3:2 tarot reading board", texto)
        self.assertNotIn("Nano Banana Pro", texto)
        self.assertNotIn("4:3", texto)

    def test_assinatura(self):
        autor = json.loads((RAIZ / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["author"]
        self.assertEqual(autor["name"], "Bruno Corrêa Souto · in/brunocsouto")
        self.assertIn("sistema por Bruno Corrêa Souto · in/brunocsouto*", (SKILL / "SKILL.md").read_text(encoding="utf-8"))

    def test_arquivos_com_hash_em_lf(self):
        for arquivo in (SCRIPT, SKILL / "references/catalogo.json"):
            self.assertNotIn(b"\r\n", arquivo.read_bytes(), arquivo)

    def test_skill_sem_pasta_fixa_nem_busca_na_raiz(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("/tmp/coiote-mistico", texto)
        self.assertNotIn("find / ", texto)
        self.assertIn("mktemp -d", texto)

    def test_skill_sem_parametros_posicionais(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\$([0-9@*]|ARGUMENTS)", texto))

    def test_pasta_da_skill_na_forma_substituida(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('D="${CLAUDE_SKILL_DIR}"', texto)
        self.assertNotIn("${CLAUDE_SKILL_DIR:-", texto)
        self.assertNotIn("sha256sum", texto)

    def test_sem_variaveis_de_ambiente_que_trocam_dados(self):
        codigo = SCRIPT.read_text(encoding="utf-8")
        self.assertNotIn("COIOTE_DIR", codigo)
        self.assertNotIn("COIOTE_CATALOGO", codigo)


def bloco_de_preparo():
    texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r"```bash\n(umask 077\n.*?)```", texto, re.S).group(1)


def achar_bash():
    """No Windows, usa o bash do Git, que fora do Git Bash não fica no PATH."""
    git = shutil.which("git") if os.name == "nt" else None
    if git:
        for pasta in Path(git).resolve().parents:
            if (pasta / "bin/bash.exe").is_file():
                return str(pasta / "bin/bash.exe")
    return shutil.which("bash")


BASH = achar_bash()


@unittest.skipUnless(BASH, "bash não encontrado")
class Preparo(unittest.TestCase):
    def rodar_bloco(self, pasta_da_skill):
        bloco = bloco_de_preparo().replace("${CLAUDE_SKILL_DIR}", pasta_da_skill)
        with tempfile.TemporaryDirectory() as tmp:
            ambiente = ambiente_isolado(tmp, TMPDIR=tmp)
            return subprocess.run([BASH, "-c", bloco], capture_output=True, text=True, env=ambiente, timeout=30)

    def test_preparo_com_a_pasta_substituida(self):
        r = self.rodar_bloco(str(SKILL))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, r"(?m)^W=/")

    def test_pasta_substituida_errada_nao_busca_no_computador(self):
        r = self.rodar_bloco("/caminho/inexistente")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("skill incompleta", r.stdout)


class Fluxo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def selar(self):
        codigo, saida = rodar(self.home, "selar", entrada=json.dumps(["a?", "b?", "c?"]))
        self.assertEqual(codigo, 0)
        return saida["selo"]

    def pasta(self):
        return Path(self.home) / ".coiote-mistico"

    def test_selar_e_abrir_com_permissoes_restritas(self):
        selo = self.selar()
        if os.name != "nt":
            self.assertEqual(self.pasta().stat().st_mode & 0o777, 0o700)
            self.assertEqual((self.pasta() / f"{selo}.json").stat().st_mode & 0o777, 0o600)
        codigo, saida = rodar(self.home, "abrir", selo, "1 2 3")
        self.assertEqual(codigo, 0)
        self.assertTrue(saida["verificado"])
        if os.name != "nt":
            self.assertEqual((self.pasta() / f"{selo}.abertura.json").stat().st_mode & 0o777, 0o600)

    def test_registro_apagado_depois_da_abertura(self):
        selo = self.selar()
        codigo, saida = rodar(self.home, "abrir", selo, "1 2 3")
        self.assertEqual(codigo, 0)
        self.assertTrue(saida["registro_apagado"])
        self.assertEqual(hashlib.sha256(saida["registro_json"].encode("utf-8")).hexdigest(), selo)
        self.assertFalse((self.pasta() / f"{selo}.json").exists())
        marcador = (self.pasta() / f"{selo}.abertura.json").read_text(encoding="utf-8")
        self.assertNotIn("a?", marcador)

    def test_acentos_na_selagem_e_na_conferencia(self):
        perguntas = ["O que a estação pede?", "Há razão no coração?", "Para onde vão os ventos?"]
        _, selado = rodar(self.home, "selar", entrada=json.dumps(perguntas, ensure_ascii=False))
        self.assertEqual(selado["perguntas"], perguntas)
        _, aberto = rodar(self.home, "abrir", selado["selo"], "1 2 3")
        _, conferido = rodar(self.home, "conferir", entrada=aberto["registro_json"])
        self.assertEqual(conferido["sha256"], selado["selo"])

    def test_reabrir_depois_de_apagado(self):
        selo = self.selar()
        rodar(self.home, "abrir", selo, "1 2 3")
        codigo, saida = rodar(self.home, "abrir", selo, "1 2 3")
        self.assertEqual((codigo, saida["erro"]), (5, "rodada_encerrada"))
        codigo, saida = rodar(self.home, "abrir", selo, "4 5 6")
        self.assertEqual((codigo, saida["erro"]), (4, "rodada_ja_aberta"))
        self.assertEqual(saida["posicoes_fixadas"], [1, 2, 3])

    def test_marcador_adulterado_ou_trocado_e_recusado(self):
        a, b = self.selar(), self.selar()
        rodar(self.home, "abrir", a, "1 2 3")
        rodar(self.home, "abrir", b, "1 2 3")
        (self.pasta() / f"{a}.abertura.json").write_text((self.pasta() / f"{b}.abertura.json").read_text())
        self.assertEqual(rodar(self.home, "abrir", a, "1 2 3")[1]["erro"], "marcador_invalido")
        (self.pasta() / f"{b}.abertura.json").write_text("[1, 2, 3]")
        self.assertEqual(rodar(self.home, "abrir", b, "1 2 3")[1]["erro"], "marcador_invalido")

    def test_registro_nao_aberto_expira(self):
        antigo = self.selar()
        caminho = self.pasta() / f"{antigo}.json"
        velho = caminho.stat().st_mtime - 8 * 24 * 3600
        os.utime(caminho, (velho, velho))
        recente = self.selar()
        self.assertFalse(caminho.exists())
        self.assertTrue((self.pasta() / f"{recente}.json").exists())

    def test_json_profundo_nao_gera_traceback(self):
        codigo, saida = rodar(self.home, "selar", entrada="[" * 100000)
        self.assertEqual(codigo, 2)
        self.assertEqual(saida["erro"], "entrada_invalida")


if __name__ == "__main__":
    unittest.main()
