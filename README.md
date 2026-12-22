# Marketplace de plugins de Bruno Corrêa Souto · in/brunocsouto

Catálogo de plugins para o Claude (claude.ai, Cowork e Claude Code).

## Plugins

| Plugin | Categoria | O que faz |
|---|---|---|
| [Coiote Místico](plugins/coiote-mistico) | Esotérico | Consulta de tarô com o baralho Rider-Waite-Smith de 78 cartas e três perguntas. O baralho é embaralhado com fonte criptográfica e o selo SHA-256 é publicado antes da escolha; depois da abertura, entrega a leitura, um comprovante que qualquer pessoa pode conferir e um prompt de imagem da tiragem no padrão MidasFlow. O registro com as perguntas é apagado logo após a abertura. Requer a execução de código ativa |
| [PharmaAI Governance](plugins/pharmaai-governance) | Regulatório | Assessoria regulatória e de governança de IA para o setor farmacêutico e da saúde, com 7 habilidades (skills): auditoria de afirmações e fontes com dossiê JSON validável; análise de vigência e aplicabilidade de normas, com a situação do ato pelo AnvisaLegis; acompanhamento de mudanças, consultas públicas e prazos; comparação de políticas com normas e lacunas; avaliação de impacto de IA; revisão de contratos de fornecedores de IA; e organização de perfil e casos |
| [Ecossistema Regulatório](plugins/ecossistema-regulatorio) | Regulatório | Assessoria técnico-regulatória para medicamentos, dispositivos médicos e inteligência artificial no Brasil, na União Europeia e nos Estados Unidos, com base de conhecimento versionada e dez modos de trabalho: consulta, estudo, enquadramento, auditoria, riscos, validação, fornecedor, mudanças, atualização e relatório |

## Como adicionar

No claude.ai: Personalizar, Plugins, Adicionar, Adicionar marketplace, informe `bcsouto/brunocsouto` e instale os plugins desejados.

No Claude Code:

```bash
claude plugin marketplace add bcsouto/brunocsouto
claude plugin install coiote-mistico@brunocsouto
claude plugin install pharmaai-governance@brunocsouto
claude plugin install ecossistema-regulatorio@brunocsouto
```

## Atualizações

As versões novas saem por este repositório. No claude.ai, abra Personalizar, Plugins, o marketplace `brunocsouto` e use "Verificar atualizações", ou ative "Sincronizar automaticamente" para receber cada versão sem ação manual. No Claude Code, rode `claude plugin update <plugin>@brunocsouto` para cada plugin instalado, ou ative a atualização automática do marketplace em `/plugin`.

## Desenvolvimento

- `tools/sincronizar_compartilhado.py` copia as referências e os modelos comuns do PharmaAI Governance, mantidos em `compartilhado/pharmaai-governance/`, para dentro de cada skill; com `--verificar`, só confere.
- `.github/workflows/validar.yml` roda a validação estrita, a conferência das cópias e os testes a cada envio.
- Cada versão publicada recebe uma tag `<plugin>--v<versão>`, criada com `claude plugin tag`.
- Relatos de segurança: veja `SECURITY.md`.

## Licença

Em todos os plugins, código sob a licença MIT; textos, instruções e imagens sob a CC BY-NC-ND 4.0 (atribuição, uso não comercial e sem obras derivadas). Cada plugin traz seu próprio `LICENSE` com a divisão exata; veja também o arquivo `LICENSE` e a pasta `LICENSES` na raiz.

Bruno Corrêa Souto · in/brunocsouto
