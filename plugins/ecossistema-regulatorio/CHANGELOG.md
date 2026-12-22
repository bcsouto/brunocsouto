# Changelog

Versões do plugin ecossistema-regulatorio, em versionamento semântico. O histórico detalhado do conteúdo regulatório fica no fim de `skills/assessoria-regulatoria/references/base-regulatoria.md`.

## 1.3.1 · 22/12/2026

- Alterado: assinatura de volta a "Bruno Corrêa Souto · in/brunocsouto". Base de conhecimento e instruções da skill sem mudança.

## 1.3.0 · 21/12/2026

Primeira versão pública, revista contra a documentação oficial de plugins e de skills da Anthropic consultada em 21/12/2026. Base de conhecimento (v1.7.0) e instruções da skill sem mudança; só a descrição que a aciona foi reordenada.

- Alterado: distribuição pelo marketplace `bcsouto/brunocsouto`, no lugar do marketplace local privado.
- Alterado: licença, de uso privado para CC BY-NC-ND 4.0 nos textos e MIT no código de teste.
- Alterado: manifesto com `homepage`, `repository` e licença em SPDX; `defaultEnabled` retirado, por repetir o valor padrão.
- Alterado: assinatura para "Bruno Corrêa Souto · in/bcsouto".
- Alterado: README refeito para quem instala, com o que o plugin executa, dados e limites.
- Alterado: `testes/roteiro.md` passou a `docs/ROTEIRO-DE-TESTES.md`.
- Corrigido: `menu` sozinho, em conversa nova, não acionava a skill. Os nomes dos modos passaram para o início da descrição, que pode ser cortada no fim quando há muitas skills instaladas.
- Adicionado: ícone em `.claude-plugin/icon.png`.
- Adicionado: `tests/test_estrutura.py`, que confere versões, autoria, limites da skill e seções citadas.

## 1.2.0 · 21/12/2026

- Alterado: base de conhecimento v1.7.0, com os dispositivos da IN 134/2022, da RDC 658/2022 e da RDC 751/2022 que os testes mostraram faltar.
- Alterado: dois exemplos de roteamento trocados, porque antecipavam os casos de teste 3 e 5.
- Alterado: o plugin passa a ser a única fonte de comportamento; instruções de projeto aposentadas.
- Adicionado: `testes/roteiro.md`, com os seis casos, critérios e resultados.
- Removido: pasta `evals/` e o uso da avaliação por linha de comando.

## 1.1.0 · 21/12/2026

- Alterado: base de conhecimento v1.6.0, com notas para o Claude Opus 5.6 na seção 9.3.
- Alterado: auditorias e relatórios devem trazer todos os achados, porque o Opus 5.6 escreve de forma mais concisa.
- Alterado: reconferência restrita ao item de que a resposta depende.
- Corrigido: nota de revisão da base sobre a conferência da RDC 340/2020.
- Corrigido: versão da base retirada dos metadados da skill, para não duplicar o que o arquivo já informa.
- Adicionado: caso de avaliação `auditoria-completa`; critério de `alteracao-samd-brasil` ajustado ao texto da RDC 751/2022.

## 1.0.0 · 20/12/2026

- Adicionado: plugin privado com a skill assessoria-regulatoria, derivada das instruções de projeto v4.0.0.
- Adicionado: base de conhecimento v1.5.0 como referência da skill, com sumário para leitura seletiva.
- Adicionado: referências separadas para modos, manutenção e exemplos de roteamento, carregadas sob demanda.
- Adicionado: cinco casos de avaliação (substituídos pelo roteiro na 1.2.0).
- Adicionado: marketplace local privado para instalação no Claude Code sem GitHub.

## Origem

| Componente | Versão de origem | Data |
|---|---|---|
| Base de conhecimento | 1.0.0 a 1.7.0 | 17/12/2026 a 21/12/2026 |
| Instruções de projeto | 1.0.0 (ChatGPT) a 4.1.0, aposentadas em 21/12/2026 | 17/12/2026 a 21/12/2026 |
