# Segurança

## Como relatar uma vulnerabilidade

Relate problemas de segurança pelo recurso de aviso privado de vulnerabilidade do GitHub (Security, Report a vulnerability) neste repositório, e não por uma issue pública. Descreva o plugin e a versão, a superfície (chat do claude.ai, Cowork ou Claude Code), o passo a passo para reproduzir e o efeito observado. O retorno inicial é dado pelo mesmo canal.

## Versões cobertas

Só a versão mais recente de cada plugin, conforme o `version` do `plugin.json`, recebe correções.

## O que cada plugin executa

- **Coiote Místico:** um script Python da biblioteca padrão (`tiragem.py`), que grava o registro da rodada em `~/.coiote-mistico/` e o apaga logo após a abertura. Sem rede, sem conector, sem hooks e sem servidor MCP.
- **PharmaAI Governance:** um validador Python offline do dossiê JSON (`validate_dossier.py`), que só lê os arquivos indicados. Sem rede, sem gravação, sem conector, sem hooks e sem servidor MCP.

O README de cada plugin descreve em detalhe o que roda e que dados usa.

## Verificação contínua

A cada envio para `main` e a cada pull request, o fluxo `.github/workflows/validar.yml` roda `claude plugin validate --strict` no marketplace e nos dois plugins, confere as cópias comuns do PharmaAI Governance e executa os testes dos dois plugins.

Bruno Corrêa Souto · in/brunocsouto
