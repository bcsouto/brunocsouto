# Marketplace de plugins by: Bruno · in/brunocsouto

Catálogo de plugins para o Claude (claude.ai, Cowork e Claude Code).

## Plugins

| Plugin | Categoria | O que faz |
|---|---|---|
| [Coiote Místico](plugins/coiote-mistico) | Esotérico | Consulta de tarô com o baralho Rider-Waite-Smith de 78 cartas e três perguntas. O baralho é embaralhado com fonte criptográfica e o selo SHA-256 é publicado antes da escolha; depois da abertura, entrega a leitura, um comprovante que qualquer pessoa pode conferir e um prompt de imagem da tiragem no padrão MidasFlow. Requer a execução de código ativa |
| [PharmaAI Governance](plugins/pharmaai-governance) | Regulatório | Assessoria regulatória e de governança de IA para o setor farmacêutico e da saúde, com 7 habilidades (skills): auditoria de afirmações e fontes com dossiê JSON validável; análise de vigência e aplicabilidade de normas, com a situação do ato pelo AnvisaLegis; acompanhamento de mudanças, consultas públicas e prazos; comparação de políticas com normas e lacunas; avaliação de impacto de IA; revisão de contratos de fornecedores de IA; e organização de perfil e casos |

## Como adicionar

No claude.ai: Personalizar, Plugins, Adicionar, Adicionar marketplace, informe `bcsouto/brunocsouto` e instale os plugins desejados.

No Claude Code:

```bash
claude plugin marketplace add bcsouto/brunocsouto
claude plugin install coiote-mistico@brunocsouto
claude plugin install pharmaai-governance@brunocsouto
```

## Licença

Em todos os plugins, código sob a licença MIT; textos, instruções e imagens sob a CC BY-NC-ND 4.0 (atribuição, uso não comercial e sem obras derivadas). Cada plugin traz seu próprio `LICENSE` com a divisão exata; veja também o arquivo `LICENSE` e a pasta `LICENSES` na raiz.

Bruno Corrêa Souto · in/brunocsouto
