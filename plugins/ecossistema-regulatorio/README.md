# Ecossistema Regulatório em Ciências da Vida 1.3.1

Autor: Bruno Corrêa Souto · in/brunocsouto

Assessoria técnico-regulatória para medicamentos, dispositivos médicos e inteligência artificial no Brasil, na União Europeia e nos Estados Unidos. Funciona no Claude (chat e Cowork) e no Claude Code.

## Instalação

No claude.ai: Personalizar, Plugins, Adicionar, Adicionar marketplace, informe `bcsouto/brunocsouto` e instale o Ecossistema Regulatório.

No Claude Code:

```bash
claude plugin marketplace add bcsouto/brunocsouto
claude plugin install ecossistema-regulatorio@brunocsouto
```

Para teste local, a partir da raiz do repositório: `claude --plugin-dir ./plugins/ecossistema-regulatorio`.

## Uso

Escreva em linguagem natural ou comece a mensagem com o nome de um modo seguido de dois-pontos, por exemplo `auditar: segue o POP de controle de acesso`. No Claude Code, a skill também pode ser chamada por `/ecossistema-regulatorio:assessoria-regulatoria`.

Para ver os modos, escreva `menu`. Se outra skill responder a essa palavra, escreva "menu da assessoria regulatória".

| Modo | Uso |
|---|---|
| consultar | Dúvida, aprofundamento ou comparação entre jurisdições |
| estudar | Estudo progressivo, casos fictícios e avaliação |
| enquadrar | Enquadramento por função e por mercado |
| auditar | Documento, requisito e evidência |
| riscos | Riscos regulatórios, de segurança, de privacidade e de IA |
| validar | Estratégia de validação |
| fornecedor | Diligência de fornecedor |
| mudancas | Impacto de mudança, incluindo PCCP |
| atualizar | Reconferência seletiva da base |
| relatorio | Relatório técnico consolidado |

Para reconferir vigências, deixe a pesquisa na web ligada.

## Componentes

| Componente | Caminho | Função |
|---|---|---|
| Skill | `skills/assessoria-regulatoria/SKILL.md` | Papel, roteamento por competência, regras de fontes, protocolo e entrega |
| Base de conhecimento | `skills/assessoria-regulatoria/references/base-regulatoria.md` | Fonte única do conteúdo regulatório, com sumário, mapa de conferência e histórico |
| Modos | `skills/assessoria-regulatoria/references/modos.md` | Execução detalhada dos dez modos |
| Manutenção | `skills/assessoria-regulatoria/references/manutencao.md` | Reconferência seletiva e proposta de nova versão da base |
| Exemplos | `skills/assessoria-regulatoria/references/exemplos.md` | Cinco exemplos de roteamento |

A skill lê o sumário da base e só as seções pertinentes. Quando o plugin PharmaAI Governance, do mesmo marketplace, está instalado, ela usa as skills dele nos fluxos especializados; sem ele, executa os modos com as próprias instruções.

## O que executa e que dados usa

O plugin é feito de instruções em Markdown. Não tem conector, servidor MCP, agente, hook nem programa executado pela skill, e não envia dados a nenhum serviço próprio. O arquivo em `tests/` serve só à conferência da estrutura no repositório. Pesquisas na web e leitura de anexos usam as ferramentas da própria sessão.

## Limites

- A base registra a situação regulatória até a data de corte informada no cabeçalho dela. Reconfira na fonte oficial toda vigência, prazo ou classificação antes de decidir.
- As respostas apoiam o trabalho de um profissional habilitado. Não são parecer jurídico, não certificam conformidade e não orientam conduta clínica.
- Os documentos enviados são tratados pela sessão do Claude em uso. Avalie sigilo e dados pessoais antes de anexá-los.

## Verificação

A partir da raiz do repositório:

```bash
claude plugin validate --strict ./plugins/ecossistema-regulatorio
python3 -I plugins/ecossistema-regulatorio/tests/test_estrutura.py
```

Esses comandos conferem a estrutura. O comportamento se testa com `docs/ROTEIRO-DE-TESTES.md`, em conversas novas, a cada nova versão da base, da skill ou do modelo.

## Licença

Textos, instruções e base de conhecimento sob a CC BY-NC-ND 4.0: cópia e redistribuição sem alterações, com crédito ao autor e sem fins comerciais. O código em `tests/` está sob a licença MIT. Veja `LICENSE` e `LICENSES/`.
