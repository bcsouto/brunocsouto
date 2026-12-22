# Histórico

## 1.1.2, 22/12/2026

- Assinatura de volta a "Bruno Corrêa Souto · in/brunocsouto" no manifesto, README, NOTICE, LICENSE e teste de autoria. Nenhuma mudança de comportamento.

## 1.1.1, 21/12/2026

- Assinatura atualizada para "Bruno Corrêa Souto · in/bcsouto" no manifesto, README, NOTICE, LICENSE e teste de autoria. O endereço do repositório não muda.
- O repositório passou a fixar o fim de linha LF (`.gitattributes`), para que a instalação no Windows grave os mesmos bytes publicados. Nenhuma mudança de comportamento nas skills nem no dossiê.

## 1.1.0, 02/12/2026

Revisão técnica contra a documentação oficial de plugins consultada em 02/12/2026.

- Estrutura: as referências comuns (`NUCLEO.md`, `FONTES.md`, `EVIDENCIA-CIENTIFICA-E-COMERCIAL.md`, `SAUDE-E-FARMA.md`) e os modelos de registro passaram para dentro de cada skill, em `references/` e `assets/`. A documentação informa que, no chat do claude.ai, só a pasta da skill é copiada para o ambiente de execução; os caminhos `../../references/` e `../../templates/` não chegavam lá. A fonte única fica em `compartilhado/pharmaai-governance/` no repositório e a ferramenta `tools/sincronizar_compartilhado.py` gera e confere as cópias.
- `validate_dossier.py`: os padrões do esquema passaram a ser conferidos com `re.fullmatch`. Com `re.search` e `$`, um ID, hash ou data com quebra de linha no fim era aceito como válido. Contrato do dossiê inalterado (1.1.0).
- `validate_dossier.py`: código reorganizado em funções curtas, uma instrução por linha, sem mudança de regra; testes do dossiê reescritos no mesmo padrão, com 3 testes novos de quebra de linha.
- Avaliações: o avaliador "skill acionada" de cada cenário passou de juiz por modelo para `tool_used` com `tool: Skill`, determinístico e sem custo; os cenários sem skill esperada usam `min: 0`, `max: 0` e `arm: both`. Rota corrigida em `r02` (auditar-evidencias) e ampliada em `r18` e `r20`; `r29` ganhou o avaliador de acionamento.
- Autoria unificada na forma canônica "Bruno Corrêa Souto · in/brunocsouto" no manifesto, README, NOTICE e LICENSE.
- README: nova seção sobre o que o plugin executa e que dados usa, explicando o aviso de execução de código do claude.ai.
- Testes de estrutura: versão lida do manifesto e conferida no README e no histórico; links de cada skill confinados à própria pasta; cópias comuns idênticas.

## 1.0.6, 28/11/2026

- Protocolo AnvisaLegis (`references/FONTES.md`): o texto de ato "vigente com alterações" é o consolidado e vale como a redação atual; ler os alteradores serve ao histórico e às datas. Deixam de ser pendência o aviso de que o texto não substitui a Publicação Oficial, a conferência no DOU sem divergência relevante e a leitura das alterações já incorporadas; aplicabilidade sem sujeito é limite de escopo em uma linha. O link "ver mais detalhes" é acionado por script, então a leitura recorre a um navegador quando só vier resumo.
- `analisar-regulacao`: remete ao texto consolidado e trata a aplicabilidade sem sujeito como limite de escopo.
- Cenário `r29`: novo avaliador `07-texto-consolidado-sem-pendencia-falsa` (7 avaliadores); referência refeita em 28/11/2026 no AnvisaLegis, sem mudança de situação: 978 vigente com alterações, 986 e 1.043 vigentes, 786 revogada.

## 1.0.5, 28/11/2026

- `validate_dossier.py`: JSON com aninhamento excessivo agora devolve `erro_execucao` e código de saída 2, em vez de um traceback (`RecursionError` incluído no tratamento de erros de `main`); teste de regressão adicionado.
- `plugin.json`: removido o e-mail do autor, que ficava exposto no repositório público.

## 1.0.4, 28/11/2026

- Removido `assets/logo-dark.svg`, não referenciado por nenhum arquivo: o diretório só aceita SVG como ícone do plugin (`assets/logo.svg`). Nenhuma mudança de comportamento.

## 1.0.3, 28/11/2026

- Texto de documentação reescrito (`CHANGELOG.md` e `evals/COMO-AVALIAR.md`) para eliminar o aviso RUNTIME_FETCH_EXEC da validação do diretório; nenhuma mudança de comportamento.

## 1.0.2, 26/11/2026

- Repositório do marketplace renomeado para `bcsouto/brunocsouto`; endereços de instalação, `homepage` e `repository` atualizados.

## 1.0.1, 26/11/2026

- Protocolo AnvisaLegis com 8 passos: "ver mais detalhes" também de cada ato do histórico (alteradores e revogados), datas de assinatura e de publicação no DOU separadas, republicação tratada como pendência de vigência, conferência dos dispositivos de vigência e prazos e registro de divergências do próprio AnvisaLegis.
- Núcleo: material citado e não fornecido é informado na primeira linha; encaminhamento entre skills declarado em uma linha; recomendação separada dos fatos também na redação.
- `analisar-regulacao`: tabela de vigência com uma linha por ato (situação, papel, assinatura, publicação, vigência, pendência).
- `auditar-evidencias`: declara o encaminhamento para outra skill e abre com a falta de material.
- Cenário de teste `r29-rdc-978-vigencia-sem-relatorio`, com 6 avaliadores, criado a partir da consulta refeita da RDC nº 978/2025 (29 cenários no total).

## 1.0.0, 26/11/2026

Primeira versão publicada no Claude.

- Sete skills: `auditar-evidencias`, `analisar-regulacao`, `acompanhar-mudancas`, `comparar-politicas`, `avaliar-governanca-ia`, `revisar-fornecedor-ia` e `configurar-assessoria`.
- Referências comuns: núcleo com tabela única de estados de suporte, tratamento de fontes com protocolo AnvisaLegis, módulo de evidência científica e comercial e módulo de saúde e medicamentos.
- Modelos de perfil, registro de evidências, lacunas e avaliação de IA.
- Contrato de dossiê JSON 1.1.0 com validador offline em Python e leitura do contrato 1.0.0.
- 28 cenários de avaliação no formato da avaliação de plugins do Claude Code.
- Licença dupla: MIT para o código, CC BY-NC-ND 4.0 para o restante.
