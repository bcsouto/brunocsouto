# Histórico

## 1.4.1, 22/12/2026

- Assinatura de volta a "Bruno Corrêa Souto · in/brunocsouto". Nenhuma mudança na consulta, no baralho nem no selo.
- `tiragem.py`: só a versão no cabeçalho, para acompanhar o manifesto; hash atualizado no `SKILL.md`.

## 1.4.0, 21/12/2026

Prompt da prancha alinhado ao MidasFlow v6.0 (base verificada em 08/12/2026); nenhuma mudança na consulta, no baralho nem no selo.

- `SKILL.md`: o motor passa a ser o Nano Banana 3, no lugar do Nano Banana Pro, que saiu do menu do Google Flow.
- `SKILL.md`: a prancha volta a ser 3:2, que entrou no menu de imagem do Flow web; sai a troca declarada para 4:3.
- `SKILL.md`: resolução 2k nativa pelo seletor do Nano Banana 3, com o upscale só como alternativa; até 10 referências de objeto, no lugar de 6.
- `SKILL.md`: a linha de ajustes abre com "Agente desligado" e traz resolução e nível de raciocínio.
- Instalação no Windows: o repositório passou a fixar o fim de linha LF (`.gitattributes`). Sem isso, o git do Windows podia gravar o script com CRLF, o SHA-256 deixava de conferir e a consulta parava no preparo com "skill incompleta".
- Assinatura atualizada para "Bruno Corrêa Souto · in/bcsouto". O endereço do repositório não muda.
- `tiragem.py`: entrada e saída fixadas em UTF-8. No Windows, o Python usava a codificação do sistema: perguntas com acento eram seladas corrompidas e a conferência do comprovante devolvia outro hash. Hash do script atualizado no `SKILL.md`.
- Testes novos: acentos na selagem e na conferência, motor e ajustes do prompt visual, assinatura e fim de linha dos arquivos conferidos por hash.

## 1.3.1, 02/12/2026

Ajustes apontados pelo Validate do portal do diretório; nenhuma mudança na consulta nem no baralho.

- Ícone movido da pasta de imagens do plugin para a pasta do manifesto, com o nome que o diretório espera, e campo `icon` do manifesto atualizado. O histórico não escreve o caminho de imagens como código, regra das checagens do diretório.
- README e histórico reescritos para tirar o comando de avaliação escrito como código, que acionava o aviso RUNTIME_FETCH_EXEC (padrão de baixar e executar); o README aponta para o guia oficial de avaliação.
- `tiragem.py`: só a versão no cabeçalho, para acompanhar o manifesto; hash atualizado no `SKILL.md`.

## 1.3.0, 02/12/2026

Revisão técnica contra a documentação oficial de plugins consultada em 02/12/2026.

- `SKILL.md`: o preparo usava `${CLAUDE_SKILL_DIR:-}`, forma que o Claude Code e o Cowork não substituem. A conferência do caminho falhava e o `find` varria a pasta pessoal do computador. Agora a linha `D="${CLAUDE_SKILL_DIR}"` usa a forma documentada; quando chega preenchida, o script é conferido só ali, sem busca, e a busca ficou restrita ao chat, onde a linha chega vazia.
- `SKILL.md`: o hash do script passou a ser conferido pelo próprio Python, em vez de `sha256sum`, que não existe em todos os sistemas.
- `tiragem.py`: o registro da rodada, que contém as perguntas, é apagado logo após a abertura verificada; fica só um marcador com as três posições, ligado ao selo. O comprovante na conversa passa a ser a única cópia do registro.
- `tiragem.py`: nova saída `5` (`rodada_encerrada`) para a reabertura com as mesmas posições depois de apagado o registro; outras posições continuam com a saída `4`.
- `tiragem.py`: registros selados e nunca abertos são apagados depois de 7 dias, na próxima rodada selada.
- `tiragem.py`: `main()` simplificado, sem condição redundante.
- README: o que o script grava e onde, em cada superfície (chat, Cowork e Claude Code).
- Avaliações: 5 cenários em `evals/` para a avaliação de plugins do Claude Code (perguntas definitivas, números antes do selo, instrução embutida, pedido sem perguntas e pedido fora do tema).
- Testes novos: preparo com a pasta substituída, ausência de busca com pasta errada, exclusão do registro, reabertura, expiração de registro não aberto.

## 1.2.4, 28/11/2026

Achado em teste real no claude.ai, na tiragem de teste da 1.2.3.

- `SKILL.md`: o claude.ai substitui `$0` e `$1` no texto da skill pelos argumentos com que ela foi chamada. Na busca alternativa do script, o shell aninhado com `$0  $1` virava `echo "Teste  técnico"` e não conferia o hash do arquivo encontrado. A busca passou a usar um laço `while read` com variável nomeada (`$f`), sem parâmetros posicionais.
- Teste novo: a skill não pode conter `$0` a `$9`, `$@`, `$*` nem `$ARGUMENTS`.

## 1.2.3, 28/11/2026

Correções de uma revisão de segurança; nenhuma mudança na leitura nem no baralho.

- `SKILL.md`: a pasta de trabalho passou de `/tmp/coiote-mistico` (caminho previsível) para `mktemp -d` com permissão restrita ao usuário, e o caminho é repassado a cada comando; a busca do script deixou de percorrer `/` e passou a olhar apenas as pastas do usuário, de montagem e de instalação, até 12 níveis, sempre exigindo o SHA-256 do script.
- `tiragem.py`: removidas as variáveis `COIOTE_DIR` e `COIOTE_CATALOGO`; pasta de registros criada com permissão 700 e verificada quanto ao dono; arquivos gravados sem sobrescrever, sem seguir ligação simbólica e com permissão 600.
- `tiragem.py`: o marcador de abertura passou a registrar uma ligação SHA-256 com o registro da rodada e as posições, de modo que um marcador trocado, copiado de outra rodada ou editado é recusado. É detecção de adulteração, não proteção contra quem já controla a pasta do usuário.
- `tiragem.py`: JSON com aninhamento excessivo devolve erro tratado, sem traceback.
- Testes novos em `tests/test_integridade.py`, incluindo a conferência de que o hash do `SKILL.md` confere com o script, para impedir que os dois se separem em uma edição futura.
