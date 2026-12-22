# Segurança

## Como relatar uma vulnerabilidade

Relate problemas de segurança pelo recurso de aviso privado de vulnerabilidade do GitHub (Security, Report a vulnerability) neste repositório, e não por uma issue pública. Descreva o plugin e a versão, a superfície (chat do claude.ai, Cowork ou Claude Code), o passo a passo para reproduzir e o efeito observado. O retorno inicial é dado pelo mesmo canal.

## Versões cobertas

Só a versão mais recente de cada plugin, conforme o `version` do `plugin.json`, recebe correções.

## O que cada plugin executa

- **Coiote Místico:** um script Python da biblioteca padrão (`tiragem.py`), que grava o registro da rodada, com as três perguntas, em `~/.coiote-mistico/` e o apaga logo após a abertura, guardando só um marcador com as três posições escolhidas. O registro de uma rodada selada e nunca aberta fica nessa pasta e só é apagado depois de 7 dias, na próxima rodada selada; para removê-lo antes, apague a pasta. Sem rede, sem conector, sem hooks e sem servidor MCP.
- **PharmaAI Governance:** um validador Python offline do dossiê JSON (`validate_dossier.py`), que só lê os arquivos indicados. Sem rede, sem gravação, sem conector, sem hooks e sem servidor MCP.
- **Ecossistema Regulatório:** só instruções em Markdown, sem programa executado pela skill. Sem conector, sem hooks e sem servidor MCP. Pesquisas na web e leitura de anexos usam as ferramentas da própria sessão.

O README de cada plugin descreve em detalhe o que roda e que dados usa.

## Verificação contínua

A cada envio para `main` e a cada pull request, o fluxo `.github/workflows/validar.yml` roda `claude plugin validate --strict` no marketplace e nos três plugins, confere as cópias comuns do PharmaAI Governance e executa os testes dos três plugins.

Bruno Corrêa Souto · in/brunocsouto
