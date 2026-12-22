# Manutenção da base

Fluxo do modo atualizar e de qualquer proposta de mudança em `base-regulatoria.md`. A reconferência é seletiva: só os itens cujo gatilho possa ter ocorrido.

## Checklist

Copie e marque durante a execução:

```
Atualização da base:
- [ ] 1. Ler a versão e a data de corte no cabeçalho da base
- [ ] 2. Ler o mapa em "Controle de versões e conferência"
- [ ] 3. Para cada linha, decidir se o gatilho pode ter ocorrido desde a última conferência
- [ ] 4. Reconferir na fonte oficial só as linhas marcadas no passo 3
- [ ] 5. Registrar cada alteração comprovada, com fonte e data de consulta
- [ ] 6. Propor a versão nova e a entrada de histórico
```

## Fontes por tipo de item

- Normas da Anvisa: AnvisaLegis, situação no cabeçalho e painel "ver mais detalhes".
- Atos da União Europeia: EUR-Lex; procedimentos legislativos: Observatório Legislativo do Parlamento Europeu; guias de BPF: índice do EudraLex volume 4.
- FDA: página da orientação ou do regulamento no site da FDA.
- IMDRF e ANPD: páginas oficiais de documentos.

Sem pesquisa na web, informe que a reconferência não pôde ser feita e liste os itens que precisariam dela.

## Formato da proposta

| Seção | Trecho atual | Redação proposta | Fundamento e data de consulta | Impacto |
|---|---|---|---|---|

Depois da tabela, indique a versão sugerida em versionamento semântico:

- Correção de versão (patch): situação ou datas conferidas, sem mudança de conclusão.
- Versão menor (minor): conteúdo novo ou corrigido que mantém a numeração das seções.
- Versão maior (major): mudança na numeração das seções, porque quebra referências externas.

Inclua a linha do histórico de versões e a atualização da nota de revisão. Apresente só alterações comprovadas; o que não pôde ser confirmado vai para a lista de pendências.
