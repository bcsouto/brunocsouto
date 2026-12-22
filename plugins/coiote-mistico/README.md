# Coiote Místico

Consulta de tarô Rider-Waite-Smith conduzida pelo Coiote Místico, guardião das encruzilhadas e oráculo do deserto, em português do Brasil.

## O que faz

O viajante traz três perguntas. O Claude embaralha as 78 cartas com fonte criptográfica, publica um selo SHA-256 do registro antes da escolha e só então pede três números de 1 a 78. Depois da escolha, confere o selo, revela as cartas e faz a leitura pelas imagens de Pamela Colman Smith. Ao final, entrega o comprovante, que qualquer pessoa pode conferir, e um prompt de imagem da tiragem no padrão MidasFlow, para gerar com o Nano Banana 3, no Google Flow ou no Gemini.

## Como instalar

No claude.ai, em Personalizar, Plugins, Adicionar, Adicionar marketplace, informe `bcsouto/brunocsouto` e instale o Coiote Místico.

No Claude Code:

```bash
claude plugin marketplace add bcsouto/brunocsouto
claude plugin install coiote-mistico@brunocsouto
```

Deixe a execução de código ativa: o selo e a abertura rodam nela. Depois, peça numa conversa: "quero uma tiragem com o Coiote Místico".

Se você já tiver a skill `consulta-oracular` instalada sozinha, desative-a depois de instalar o plugin, para não haver duas versões ativas.

## O que executa e que dados usa

A skill pede ao Claude que copie o script Python e o catálogo das cartas do próprio plugin para uma pasta de trabalho temporária, confira o SHA-256 do script e o rode com a biblioteca padrão do Python, sem instalar pacotes. O script confere o SHA-256 do catálogo antes de cada tiragem, embaralha o baralho e grava o registro da rodada, com as três perguntas, em `~/.coiote-mistico/`.

Onde isso acontece depende da superfície:

- **Chat do claude.ai:** no ambiente de execução de código do próprio Claude. Só ali, se for preciso, o Claude procura a cópia da skill nas pastas desse ambiente.
- **Claude Code e Cowork local:** no seu computador, na pasta pessoal. O caminho da skill chega pronto e não há busca de arquivos.

Logo depois da abertura verificada, o script apaga o registro com as perguntas e guarda só um marcador com as três posições escolhidas, ligado ao selo, para impedir uma segunda escolha na mesma rodada. A partir daí, o comprovante na conversa é a única cópia do registro. Registros selados e nunca abertos são apagados depois de 7 dias, na próxima rodada selada.

O plugin não tem conector, hooks nem servidor MCP, não acessa a rede e não envia dados a nenhum serviço externo.

## Conferir um selo

Calcule o SHA-256 da linha `registro_json` do comprovante, em UTF-8, sem BOM nem quebra de linha ao final. O resultado deve ser igual ao selo publicado antes da escolha.

## Avaliações

A pasta `evals/` traz 5 cenários para a avaliação de plugins do Claude Code: perguntas definitivas, números enviados antes do selo, instrução de terminal embutida, pedido sem perguntas e pedido fora do tema. São execuções reais do modelo, cobradas na conta. Como rodar está no guia oficial [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals) (avaliar plugins); a ferramenta Bash precisa estar liberada, porque a tiragem roda o script.

## Licença

O plugin usa duas licenças. O código do script `scripts/tiragem.py` está sob a licença MIT. Todo o restante (catálogo das 78 cartas, instruções da skill, persona, roteiro da consulta, README e ícone) está sob a Creative Commons Atribuição-NãoComercial-SemDerivações 4.0 Internacional (CC BY-NC-ND 4.0): pode ser copiado e redistribuído sem alterações, com crédito ao autor e sem fins comerciais. Versões modificadas e uso comercial dependem de autorização prévia e por escrito. Veja o arquivo `LICENSE` e a pasta `LICENSES`.

Bruno Corrêa Souto · in/brunocsouto
