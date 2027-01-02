# Bat.a11y

**Escute. Sinta. Abra o caminho.** · *Listen. Feel. Open the way.*

Jogo gratuito e bilíngue (PT/EN) para aprender **acessibilidade digital**: HTML semântico, contraste, teclado, texto alternativo, formulários, ARIA, imagens, legenda e Libras, linguagem simples, leitores de tela, axe-core, WCAG 2.2, leis e testes com pessoas. É o 56º jogo da [Code Fauna](https://yucavalcante.com/code-fauna/).

- Jogar: https://yucavalcante.com/bat-a11y/
- Ementa: https://yucavalcante.com/bat-a11y/ementa/
- Aulas para ler, sem JavaScript: https://yucavalcante.com/bat-a11y/aulas/

## O que tem

- 12 mundos, 36 missões, um caso novo em cada uma e um projeto final com nota. Cerca de 16 horas.
- **HTML de verdade, em quatro passagens**: a mesma página como ela aparece, só com o teclado, na ordem da leitura e com 400% de zoom. Conserte e veja o que mudou em cada uma.
- **Duas formas de responder**: escrever o HTML e o CSS, ou escolher as mudanças, para quem não programa.
- **Oficina livre**: a sua página nas quatro passagens, com o axe-core; conta de contraste; lista de verificação em Markdown; e uma cena de papel para montar e descrever.
- Certificado, revisão espaçada, "Já sei um pouco" e conta.

## O que a passagem de leitura é, e o que não é

O jogo calcula o papel, o nome e o estado de cada elemento (`js/passagens/leitura.js`) e mostra em ordem o que um leitor de tela encontraria. O teste `testes/leitura.mjs` compara esse cálculo com a árvore de acessibilidade do Chromium em todas as páginas do jogo. Cada leitor de tela fala do seu jeito: a passagem ensina a procurar, e **não substitui** NVDA, JAWS, VoiceOver, TalkBack nem o teste com pessoas com deficiência. Até agora, o jogo não passou por nenhum desses testes, e as páginas dizem isso.

## Como mexer

Site estático, sem etapa de build. Para abrir: `python3 -m http.server 8765` na raiz.

| Onde | O quê |
| --- | --- |
| `ferramentas/ato1.py` a `ato4.py`, `projeto_final.py` | missões e projeto, nos dois idiomas |
| `ferramentas/gerar_conteudo.py`, `gerar_paginas.py` | escrevem `conteudo/jogo.json` e as páginas |
| `ferramentas/arte/` | recorta e sombreia cenas, personagens e peças em papel com relevo |
| `js/passagens/` | a página isolada (`pagina.js`), a leitura, o contraste, as metas de cada exercício e a tela com as quatro passagens |
| `js/jogo/tipos.js` | os exercícios próprios: corrigir, campos, escrever, orçamento e contraste |
| `js/jogo/oficina.js` | a oficina livre |

## Testes

```sh
python3 ferramentas/gerar_conteudo.py --conferir && python3 ferramentas/gerar_paginas.py --conferir && python3 ferramentas/conferir_respostas.py
mkdir -p code-fauna/js && echo "// vazio" > code-fauna/js/medicao.js
npm install --no-save playwright && python3 -m http.server 8765 &
node ferramentas/conferir_exercicios.mjs && node testes/leitura.mjs && node testes/jogo.mjs && node testes/conta.mjs && node testes/acessibilidade.mjs
```

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Fontes Atkinson Hyperlegible e JetBrains Mono sob SIL OFL (`fontes/`). O [axe-core](https://github.com/dequelabs/axe-core), da Deque, vai em `js/vendor/` sob MPL 2.0. Nome e logo seguem a política de marca da Code Fauna.
