# Como contribuir

1. Abra uma issue contando o que quer mudar.
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`, dizendo o que muda e como testar.
3. Missões ficam em `ferramentas/ato1.py` a `ato4.py`; o projeto, em `ferramentas/projeto_final.py`. Depois de editar:

   ```sh
   python3 ferramentas/gerar_conteudo.py
   python3 ferramentas/gerar_paginas.py
   python3 ferramentas/conferir_respostas.py
   node ferramentas/conferir_exercicios.mjs http://localhost:8765/   # com um servidor local na raiz
   ```

   Nunca edite à mão `conteudo/jogo.json`, `index.html`, `ementa/`, `aulas/` ou `404.html`. Ao mudar `css/`, suba `V` em `gerar_paginas.py`.
4. Rode os testes do README. O check `conteudo` precisa passar.

## Regras de conteúdo

- Todo texto em português e inglês. Linguagem simples; termo técnico explicado na hora.
- A barreira está no produto, nunca na pessoa. Personagem com deficiência tem profissão, opinião e humor; ninguém é exemplo de superação nem vítima.
- Nada de simular deficiência com olho vendado ou mouse tremendo. As passagens mostram a página, não a pessoa.
- Página de exercício tem conserto conferido nos dois idiomas, e nenhuma mudança errada passa sozinha. Toda página traz "A tela em palavras".
- Nenhum exercício depende de enxergar cor, ouvir som ou usar o mouse.
- Não escrever que algo "está acessível" por causa de nota de ferramenta. Não dizer que houve teste com pessoas ou com leitor de tela se não houve.
- Número e norma citados vão com data em `js/jogo/paginas.js`. Critério da WCAG vai com número, nome e nível.
- Libras é língua, com gramática própria: nada de vídeo gerado por programa apresentado como tradução.

O currículo segue o [GDD do Bat.a11y](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/bat-a11y.md).

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
