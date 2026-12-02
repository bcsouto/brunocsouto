# Documentação oficial Anthropic consultada

Consultas em 26 de novembro e 2 de dezembro de 2026. Registro das regras que orientaram a conversão e a revisão 1.1.0; não garante comportamento futuro de cada superfície.

- [Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference) (referência do manifesto): manifesto em `.claude-plugin/plugin.json`, demais componentes na raiz; `name` em kebab-case é o único campo obrigatório e prefixa todas as skills; campos de topo desconhecidos são descartados com aviso; `skills/` é varrido por padrão; caminhos declarados começam com `./`; `${CLAUDE_PLUGIN_ROOT}` muda a cada atualização e não deve guardar estado; plugins com diretório `bin/` não são instalados no Claude.ai nem no Cowork; `claude plugin validate` é a verificação autoritativa.
- [Skills no Claude Code](https://code.claude.com/docs/en/skills): skills de plugin são invocadas como `/plugin:skill`; arquivos de apoio são referenciados por caminho relativo ao `SKILL.md`; descrição mais `when_to_use` é truncada em 1.536 caracteres na listagem; fora do Claude Code apenas `name`, `description`, `license`, `compatibility`, `metadata` e `allowed-tools` são aceitos no frontmatter.
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (boas práticas de autoria): `name` com até 64 caracteres em minúsculas, números e hífens, sem "anthropic" ou "claude"; `description` com até 1.024 caracteres, em terceira pessoa, dizendo o que faz e quando usar; corpo do `SKILL.md` abaixo de 500 linhas; referências a um nível de profundidade; barras normais em caminhos; ao menos três avaliações.

Decorrências aplicadas: frontmatter restrito a `name` e `description` para funcionar em todas as superfícies; a antiga opção `allow_implicit_invocation: false` de `configurar-assessoria` virou restrição explícita na descrição, porque `disable-model-invocation` é aceito só no Claude Code; nenhum diretório `bin/`.

## Revisão de 2 de dezembro de 2026

- [Create custom skills](https://claude.com/docs/skills/how-to) (criar skills): arquivos de apoio ficam em `references/`, `assets/` e `scripts/` ao lado do `SKILL.md`; no chat do claude.ai, a pasta inteira da skill é copiada para o ambiente de execução de código, e o Claude Code e o Cowork substituem `${CLAUDE_SKILL_DIR}` pela pasta da skill. Decorrência: referências e modelos comuns passaram para dentro de cada skill.
- [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals) (avaliar plugins): cada cenário deve ter um avaliador do resultado e um dos passos; `tool_used` com `tool: Skill` confere o acionamento sem custo; para "não acionar", `min: 0`, `max: 0` e `arm: both`.
- [Plugin pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist) (checagens antes do envio ao diretório): README de 40 palavras ou mais, licença, arquivos de até 256 KiB, nenhum arquivo de sistema, e descrição no README de tudo o que o plugin executa, envia ou busca.
- [Plugin feature support across platforms](https://claude.com/docs/plugins/platform-support) (suporte por superfície): skills carregam no chat, no Cowork e no Claude Code; um diretório `bin/` impede a instalação no claude.ai e no Cowork.
- [Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish) (publicar): `claude plugin validate --strict` antes de cada versão, `version` incrementado a cada envio e tags com `claude plugin tag`.

