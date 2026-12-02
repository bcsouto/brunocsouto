"""Copia os arquivos comuns do PharmaAI Governance para dentro de cada skill e confere as cópias.

No chat do claude.ai, só a pasta de cada skill chega ao ambiente de execução, então cada skill
leva a própria cópia das referências e dos modelos que usa. A fonte única fica em
compartilhado/pharmaai-governance/, fora da pasta distribuída.

Uso: python3 tools/sincronizar_compartilhado.py [--verificar]
"""
# SPDX-License-Identifier: MIT
import argparse
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
FONTE = RAIZ / 'compartilhado/pharmaai-governance'
SKILLS = RAIZ / 'plugins/pharmaai-governance/skills'
REFERENCIAS = ('NUCLEO.md', 'FONTES.md', 'EVIDENCIA-CIENTIFICA-E-COMERCIAL.md', 'SAUDE-E-FARMA.md')
MODELOS = {
    'acompanhar-mudancas': ('PERFIL.md', 'LACUNAS.md'),
    'analisar-regulacao': ('REGISTRO-EVIDENCIAS.md',),
    'auditar-evidencias': ('REGISTRO-EVIDENCIAS.md',),
    'avaliar-governanca-ia': ('AVALIACAO-IA.md',),
    'comparar-politicas': ('LACUNAS.md',),
    'configurar-assessoria': ('PERFIL.md',),
    'revisar-fornecedor-ia': (),
}


def pares():
    for skill, modelos in MODELOS.items():
        for nome in REFERENCIAS:
            yield FONTE / 'references' / nome, SKILLS / skill / 'references' / nome
        for nome in modelos:
            yield FONTE / 'templates' / nome, SKILLS / skill / 'assets' / nome


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--verificar', action='store_true', help='Só confere; não grava')
    args = parser.parse_args()
    divergentes = []
    for origem, destino in pares():
        conteudo = origem.read_bytes()
        if destino.is_file() and destino.read_bytes() == conteudo:
            continue
        if args.verificar:
            divergentes.append(str(destino.relative_to(RAIZ)))
            continue
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(conteudo)
        print('atualizado:', destino.relative_to(RAIZ))
    if divergentes:
        print('Cópias divergentes da fonte comum:', *divergentes, sep='\n  ')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
