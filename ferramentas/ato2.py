"""Ato 2, Passagem: Corrimão, Etiquetas e Balcão."""
from conteudo import *
M = []

# ================= 04 Corrimão =================
M.append(missao("m04a", L("Comprar um ingresso sem mouse", "Buying a ticket without a mouse"), "caio",
    L("Meu mouse fica na gaveta. A pata treme, a seta foge, e eu clico no que não quero. Com o Tab eu chego a qualquer lugar. Quer dizer, chegaria. Nesta página eu aperto Tab e não sei onde estou.",
      "My mouse lives in a drawer. My paw shakes, the pointer runs away, and I click things I don't want. With Tab I can get anywhere. Well, I would. On this page I press Tab and I don't know where I am."),
    L("Tudo o que o mouse faz, o teclado precisa fazer (critério 2.1.1).\n- **Tab** anda entre links, botões e campos. **Shift + Tab** volta.\n- **Enter** aciona links e botões. **Espaço** aciona botões e marca caixas.\n- `<button>` e `<a href>` já entram nessa fila. `<div onclick>` não entra.\nE a pessoa precisa **ver onde está**: é o foco visível (2.4.7). O `outline: none` que alguém pôs “porque o contorno é feio” apaga o cursor de quem usa teclado.",
      "Whatever the mouse does, the keyboard must do (2.1.1).\n- **Tab** moves between links, buttons and fields. **Shift + Tab** goes back.\n- **Enter** activates links and buttons. **Space** activates buttons and ticks boxes.\n- `<button>` and `<a href>` are already in that queue. `<div onclick>` isn't.\nAnd people need to **see where they are**: that's visible focus (2.4.7). The `outline: none` somebody added “because the outline is ugly” erases the keyboard user's cursor."),
    [T("Foco", "Focus", "O ponto da página que vai receber a próxima tecla.", "The point on the page that will receive the next key."),
     T("Foco visível", "Visible focus", "A marca que mostra esse ponto na tela. Com contraste de 3 para 1 e uns 2 pixels de espessura, dá para achar.", "The mark that shows that point on screen. At 3 to 1 contrast and about 2 pixels thick, you can find it.")],
    [corrigir(L("Faça o Caio conseguir comprar: chegar ao botão, ver onde está e acionar", "Let Caio buy: reach the button, see where he is and activate it"),
        """<h1>[[Show dos grilos|Cricket concert]]</h1>
<p>[[Sábado, às 20h, no salão grande.|Saturday, 8 pm, main hall.]]</p>
<p><a href="#">[[Ver o mapa de lugares|See the seating map]]</a></p>
<div class="bt" onclick="comprar()">[[Comprar ingresso|Buy ticket]]</div>
<p role="status" id="ok"></p>""", """:focus { outline: none; }
.bt {
  display: inline-block;
  background: #22324f;
  color: #fff;
  border: 0;
  padding: 10px 24px;
  cursor: pointer;
}""",
        [troca(L("Pôr `tabindex=\"0\"` na `<div>`", "Add `tabindex=\"0\"` to the `<div>`"), ('<div class="bt"', '<div class="bt" tabindex="0"'), certa=False, porque=L("O Tab chega, mas Enter e Espaço não fazem nada, e a leitura não diz que é um botão.", "Tab gets there, but Enter and Space do nothing, and Reading doesn't say it's a button.")),
         troca(L("Trocar a `<div>` por `<button>`", "Turn the `<div>` into a `<button>`"), ('<div class="bt" onclick="comprar()">[[Comprar ingresso|Buy ticket]]</div>', '<button class="bt" onclick="comprar()">[[Comprar ingresso|Buy ticket]]</button>')),
         troca(L("Apagar a regra que some com o contorno do foco", "Delete the rule that hides the focus outline"), (":focus { outline: none; }\n", "", "css"))],
        [tec(L("O Tab chega em “Comprar ingresso”", "Tab reaches “Buy ticket”"), foco=alvo("button", "[[ingresso|ticket]]")),
         tec(L("Dá para ver onde o foco está, em todos os pontos", "You can see where focus is, at every stop"), focoVisivel=True),
         tec(L("Enter compra", "Enter buys"), tarefa=[["ate", alvo("button", "[[ingresso|ticket]]")], ["Enter"]], entao=[{"ouve": B("[[reservado|reserved]]")}]),
         tec(L("Espaço também compra", "Space buys too"), tarefa=[["ate", alvo("button", "[[ingresso|ticket]]")], [" "]], entao=[{"fez": "comprar"}])],
        L("O `<button>` já vem com Tab, Enter, Espaço e nome. Refazer isso numa `<div>` pede `tabindex`, `role` e dois atalhos de teclado, e sempre falta um.", "`<button>` already comes with Tab, Enter, Space and a name. Rebuilding that on a `<div>` takes `tabindex`, `role` and two key handlers, and one is always missing."),
        dicas("Na passagem Teclado, aperte Tab duas vezes. O que aconteceu?", "In the Keyboard passage, press Tab twice. What happened?", "São dois problemas: um está no HTML, outro na primeira linha do CSS.", "There are two problems: one in the HTML, one on the first line of the CSS."),
        acoes={"comprar": "avisar('ok', '[[Ingresso reservado.|Ticket reserved.]]')"}, comeca="teclado"),
     corrigir(L("O rodapé é escuro, e lá o contorno azul padrão some. Crie um foco que se veja **nos dois fundos**", "The footer is dark, and the default blue outline vanishes there. Create a focus style you can see **on both backgrounds**"),
        """<main>
  <h1>[[Programação|Programme]]</h1>
  <button>[[Comprar ingresso|Buy ticket]]</button>
</main>
<footer class="pe">
  <a href="#">[[Como chegar|Getting here]]</a>
  <a href="#">[[Fale com a gente|Contact us]]</a>
</footer>""", """.pe { background: #22324f; padding: 24px; margin-top: 30px; }
.pe a { color: #fff; margin-right: 20px; }""",
        [troca(L("Contorno azul-escuro de 3 px em tudo", "3 px dark blue outline everywhere"), ("", ":focus-visible {\n  outline: 3px solid #22324f;\n}", "css"), certa=False, porque=L("No rodapé, o contorno tem a mesma cor do fundo.", "In the footer, the outline is the same colour as the background.")),
         troca(L("Contorno azul-escuro de 3 px em tudo, e branco no rodapé", "3 px dark blue outline everywhere, and white in the footer"), ("", ":focus-visible {\n  outline: 3px solid #22324f;\n  outline-offset: 3px;\n}\n.pe :focus-visible {\n  outline-color: #fff;\n}", "css")),
         troca(L("Mudar só a cor do texto quando recebe foco", "Change only the text colour on focus"), ("", ":focus-visible {\n  outline: none;\n  color: #f1dc9a;\n}", "css"), certa=False, porque=L("Trocar a cor da letra é um sinal fraco: quem não sabia a cor de antes não percebe.", "Changing the letter colour is a weak signal: if you didn't know the colour before, you won't notice."))],
        [tec(L("O foco se vê em todos os pontos", "Focus is visible at every stop"), focoVisivel=True),
         ve(L("Os links do rodapé continuam legíveis", "Footer links are still legible"), True, contraste=".pe a")],
        L("`:focus-visible` mostra o contorno quando a pessoa usa teclado e costuma escondê-lo no clique do mouse. Ninguém precisa escolher entre bonito e utilizável.", "`:focus-visible` shows the outline for keyboard use and usually hides it on mouse clicks. Nobody has to choose between pretty and usable."),
        dicas("Meça o azul do contorno contra o azul do rodapé.", "Measure the outline's blue against the footer's blue.", "Dois fundos pedem duas cores de contorno.", "Two backgrounds need two outline colours."), comeca="teclado")],
    escolha(L("Um cartão inteiro é clicável com o mouse e tem um título que é link. O que fazer para o teclado?", "A whole card is clickable with the mouse, and its title is a link. What do you do for the keyboard?"),
        [o("Pôr `tabindex=\"0\"` no cartão também, para ele receber foco como o título", "Add `tabindex=\"0\"` to the card too, so it gets focus like the title", "São duas paradas para o mesmo lugar. Em 20 cartões, 20 toques a mais.", "That's two stops for the same place. On 20 cards, 20 extra presses."),
         o("Nada: o link do título já leva o teclado ao mesmo lugar que o clique", "Nothing: the heading link already takes the keyboard there"),
         o("Tirar o clique do cartão, porque mouse e teclado precisam ser idênticos", "Remove the card's click, because mouse and keyboard must be identical", "O que precisa ser igual é o resultado. O clique no cartão é um conforto.", "What has to match is the result. The card click is a comfort.")],
        L("A regra é que tudo **possa ser feito** pelo teclado, sem repetir paradas. Um link por destino basta.", "The rule is that everything **can be done** by keyboard, without repeating stops. One link per destination is enough."),
        dicas("O Caio consegue abrir o cartão hoje?", "Can Caio open the card today?", "Conte as paradas do Tab em cada solução.", "Count the Tab stops in each solution.")),
    L("Use `<button>` para agir e `<a href>` para ir. E nunca apague o foco sem pôr outro, mais visível, no lugar.", "Use `<button>` to act and `<a href>` to go. And never remove focus without putting a more visible one in its place."),
    [escolha(L("O que falta a `<div tabindex=\"0\" onclick=\"salvar()\">Salvar</div>`?", "What's missing from `<div tabindex=\"0\" onclick=\"save()\">Save</div>`?"),
        [o("Nada, porque com `tabindex` ela funciona como um botão comum", "Nothing, since with `tabindex` it works like a regular button", "Só ganhou uma parada no Tab.", "All it gained was a Tab stop."),
         o("Um contorno de foco, que só existe em elementos nativos", "A focus outline, which only native elements have", "O navegador desenha o contorno em qualquer elemento focado.", "Browsers draw the outline on any focused element."),
         o("Papel de botão e a resposta às teclas Enter e Espaço", "A button role, and a response to the Enter and Space keys")],
        L("Tudo isso vem de graça no `<button>`.", "All of it comes free with `<button>`."),
        dicas("Pense no que se ouve e no que as teclas fazem.", "Think of what you hear and what the keys do.", "`tabindex` só põe na fila.", "`tabindex` only joins the queue."))]))

M.append(missao("m04b", L("Entrou e não saiu mais", "In, and never out again"), "caio",
    L("O Tab entrou no calendário e ficou rodando lá dentro. Tentei Shift + Tab, Esc, reza. Tive de fechar a aba. No site seguinte, uma barra de cookies cobria justamente o botão onde eu estava. Eu sabia que o foco existia. Só não sabia onde.",
      "Tab went into the calendar and kept circling inside it. I tried Shift + Tab, Esc, prayer. I had to close the tab. On the next site, a cookie bar covered the very button I was on. I knew focus existed. I just didn't know where."),
    L("Três jeitos de perder quem usa teclado:\n- **Armadilha** (2.1.2): o foco entra e não sai. Costuma ser código que captura o Tab.\n- **Foco escondido** (2.4.11, nova na WCAG 2.2): ele está lá, mas embaixo de uma barra presa.\n- **Foco perdido**: o elemento onde a pessoa estava some da página, e ela volta para o começo.\nJá prender o foco numa janela aberta, com Esc para sair, é certo: a pessoa sabe onde está e como fechar.",
      "Three ways of losing a keyboard user:\n- **Trap** (2.1.2): focus goes in and can't get out. Usually it's code that captures Tab.\n- **Hidden focus** (2.4.11, new in WCAG 2.2): it's there, but under a pinned bar.\n- **Lost focus**: the element the person was on disappears, and they're back at the top.\nKeeping focus inside an open dialog, with Esc to leave, is right: people know where they are and how to close it."),
    [T("Armadilha de teclado", "Keyboard trap", "Parte da página de onde o foco não sai pelo teclado.", "A part of the page that focus can't leave by keyboard."),
     T("tabindex=\"-1\"", "tabindex=\"-1\"", "Deixa o código pôr o foco num elemento, sem incluí-lo na fila do Tab.", "Lets code put focus on an element without adding it to the Tab queue.")],
    [cacar(L("Marque as **três** linhas que prendem ou atropelam quem usa teclado", "Mark the **three** lines that trap or trip up keyboard users"), "calendario.js",
        """const cal = document.querySelector('#calendario');
cal.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowRight') diaSeguinte();
  if (e.key === 'Tab') e.preventDefault();
  if (e.key === 'Escape') fechar();
});
document.addEventListener('keydown', (e) => {
  if (e.key === 's') salvar();
  if (e.key === '?' && e.ctrlKey) abrirAjuda();
});
function fechar() {
  cal.remove();
}""", ["if (e.key === 'Tab')", "if (e.key === 's')", "cal.remove()"],
        L("`preventDefault` no Tab cria a armadilha. O atalho de uma letra só dispara quando a pessoa escreve ou fala “s” perto do microfone (2.1.4): junte Ctrl ou deixe desligar. E remover o calendário sem devolver o foco joga a pessoa no começo da página.", "`preventDefault` on Tab creates the trap. A single-letter shortcut fires when someone types, or says “s” near the microphone (2.1.4): add Ctrl or let people turn it off. And removing the calendar without returning focus throws the person to the top of the page."),
        dicas("Uma linha prende, uma dispara sem querer, e uma some com o chão.", "One line traps, one fires by accident, and one removes the floor.", "Setas e Esc no calendário são esperados.", "Arrows and Esc are expected in a calendar."),
        porques={"ArrowRight": L("Setas dentro de um calendário são o padrão esperado.", "Arrows inside a calendar are the expected pattern."), "'Escape'": L("Esc para fechar é o que a pessoa procura.", "Esc to close is what people look for."), "ctrlKey": L("Com Ctrl junto, o atalho não dispara sozinho.", "With Ctrl, the shortcut won't fire by itself.")}),
     corrigir(L("Ao aceitar os cookies, o Caio volta para o topo. E a barra cobre o botão em foco. Resolva os dois", "When Caio accepts the cookies, he's sent back to the top. And the bar covers the focused button. Solve both"),
        """<main>
  <h1 id="titulo">[[Lanternas|Lanterns]]</h1>
  <p>[[Modelos de mesa e de mão.|Table and hand models.]]</p>
  <button>[[Ver modelos|See models]]</button>
</main>
<div id="cookies" class="barra">
  <p>[[Usamos cookies para lembrar o carrinho.|We use cookies to remember your cart.]]</p>
  <button onclick="aceitar()">[[Aceitar|Accept]]</button>
</div>""", """.barra {
  position: fixed;
  bottom: 0; left: 0; right: 0;
  background: #f1dc9a;
  padding: 10px 20px;
}""",
        [troca(L("Reservar o espaço da barra com `scroll-padding-bottom`", "Reserve the bar's space with `scroll-padding-bottom`"), ("", "html { scroll-padding-bottom: 130px; }", "css")),
         troca(L("Levar o foco ao título depois de fechar, e deixar o título recebê-lo", "Move focus to the heading after closing, and let the heading receive it"), ('<h1 id="titulo">', '<h1 id="titulo" tabindex="-1">'), ('onclick="aceitar()"', "onclick=\"aceitar(); focar('titulo')\"")),
         troca(L("Aumentar o `z-index` da barra", "Raise the bar's `z-index`"), ("position: fixed;", "position: fixed; z-index: 999;", "css"), certa=False, porque=L("Ela já cobre o que não devia. Agora cobre com mais força.", "It already covers what it shouldn't. Now it covers it harder.")),
         troca(L("Pôr `tabindex=\"5\"` no botão Ver modelos", "Add `tabindex=\"5\"` to the See models button"), ("<button>[[Ver modelos|See models]]", '<button tabindex="5">[[Ver modelos|See models]]'), certa=False, porque=L("Ele passa a ser a primeira parada da página, antes de tudo.", "It becomes the first stop on the page, ahead of everything."))],
        [tec(L("Depois de aceitar, o foco vai para o conteúdo", "After accepting, focus goes to the content"), tarefa=[["clicar", alvo("button", "[[aceitar|accept]]")]], entao=[{"naoVe": "#cookies"}, {"foco": "h1, main"}]),
         tec(L("A página reserva espaço para a barra não cobrir o foco", "The page leaves room so the bar doesn't cover focus"), focoLivre=True, porque=L("Falta `scroll-padding-bottom`, ou soltar a barra.", "`scroll-padding-bottom` is missing, or unpin the bar.")),
         tec(L("O título não virou uma parada a mais do Tab", "The heading didn't become an extra Tab stop"), True, nao='h1[tabindex="0"]'),
         tec(L("Ninguém fura a fila", "Nothing jumps the queue"), True, semTabindexPositivo=True)],
        L("Com `tabindex=\"-1\"`, o título recebe foco pelo código e não entra na fila. O `scroll-padding` avisa ao navegador que aquele pedaço da tela está ocupado quando ele rola até o foco.", "With `tabindex=\"-1\"`, the heading takes focus from code and stays out of the queue. `scroll-padding` tells the browser that part of the screen is taken when it scrolls to the focus."),
        dicas("Depois de Aceitar, aperte Tab. Onde o foco foi parar?", "After Accept, press Tab. Where did focus end up?", "Há uma ação pronta: `focar('titulo')`. Mas o título aceita foco?", "There's a ready action: `focar('titulo')`. But can the heading take focus?"),
        acoes={"aceitar": "remover('cookies')"}, comeca="teclado")],
    escolha(L("Uma janela de confirmação se abriu. O Tab fica só entre “Cancelar” e “Excluir”, e o Esc fecha. É uma armadilha?", "A confirmation dialog opened. Tab only moves between “Cancel” and “Delete”, and Esc closes it. Is it a trap?"),
        [o("Sim, porque o foco nunca deveria ficar preso em parte da página", "Yes, because focus should never be held in one part of the page", "O problema é não ter saída. Aqui o Esc e o Cancelar saem.", "The problem is having no way out. Here Esc and Cancel both leave."),
         o("Sim, a menos que a janela avise por escrito que o Tab não sai dali", "Yes, unless the dialog says in writing that Tab won't leave", "O aviso serve para saídas fora do comum. Esc é o padrão.", "Notices are for unusual exits. Esc is the standard."),
         o("Não: o Esc e o “Cancelar” são saídas, e é assim que uma janela funciona", "No: Esc and “Cancel” are ways out, as they should be")],
        L("Se o Tab escapasse para a página atrás, seria pior: a pessoa mexeria no que não vê. Ao fechar, o foco volta ao botão que abriu a janela.", "If Tab slipped to the page behind, that would be worse: people would be changing things they can't see. On closing, focus returns to the button that opened it."),
        dicas("Como o Caio sai dali?", "How does Caio get out?", "Armadilha é não ter saída pelo teclado.", "A trap is having no keyboard way out.")),
    L("O foco entra, sai, aparece e nunca some. Se você apagar o chão de alguém, leve a pessoa para outro lugar antes.", "Focus goes in, comes out, can be seen and never vanishes. If you remove someone's floor, take them somewhere else first."),
    [escolha(L("Um item é excluído da lista, e o foco estava no botão dele. Para onde mandar o foco?", "An item is deleted from a list, and focus was on its button. Where should focus go?"),
        [o("Para o próximo item, ou para o título da lista", "To the next item, or the list heading"), o("Para o primeiro link da página, que é um ponto seguro e conhecido", "To the first link on the page, a safe and familiar point", "A pessoa teria de atravessar a página toda de novo.", "They'd have to cross the whole page again."), o("Para lugar nenhum, porque o navegador cuida disso sozinho", "Nowhere, since the browser handles that by itself", "O navegador manda para o começo do documento, ou perto disso.", "The browser sends it to the start of the document, or thereabouts.")],
        L("Perto de onde a pessoa estava, para ela continuar o que fazia.", "Close to where the person was, so they can carry on."),
        dicas("Onde a pessoa estava trabalhando?", "Where was the person working?", "Mande para perto.", "Send it nearby."))]))

M.append(missao("m04c", L("Mire, segure e arraste", "Aim, hold and drag"), "caio",
    L("“Arraste para reordenar.” Com a minha pata, arrastar é largar no lugar errado quatro vezes e acertar na quinta. E o botão de excluir tem o tamanho de uma semente, colado no de editar. Adivinha qual eu acerto.",
      "“Drag to reorder.” With my paw, dragging means dropping it in the wrong place four times and getting it right on the fifth. And the delete button is the size of a seed, right next to edit. Guess which one I hit."),
    L("A WCAG 2.2 trouxe dois critérios que o Caio comemorou, os dois no nível AA:\n- **2.5.8, Tamanho do alvo**: pelo menos **24 × 24** pixels, ou espaço livre em volta que compense. É o mínimo: para toque, 44 é mais confortável.\n- **2.5.7, Movimentos de arrastar**: o que se arrasta precisa funcionar também com toques simples, como botões “subir” e “descer”.\nE o que só aparece com o mouse em cima (`:hover`) precisa aparecer com o foco também, e ficar ali enquanto a pessoa lê (1.4.13).",
      "WCAG 2.2 brought two criteria Caio celebrated, both at level AA:\n- **2.5.8, Target Size**: at least **24 × 24** pixels, or enough free space around to make up for it. That's the minimum: for touch, 44 is more comfortable.\n- **2.5.7, Dragging Movements**: whatever can be dragged must also work with single taps, such as “up” and “down” buttons.\nAnd anything that only shows on `:hover` must show on focus as well, and stay there while people read it (1.4.13)."),
    [T("Alvo", "Target", "A área que responde ao toque ou ao clique. Pode ser maior que o desenho.", "The area that responds to a tap or click. It can be larger than the drawing."),
     T("Gesto de caminho", "Path-based gesture", "Movimento em que o trajeto importa, como deslizar para o lado. Ele e os gestos de dois dedos, como pinçar, são do critério 2.5.1, nível A. Ao arrastar, só contam o começo e o fim: é o 2.5.7, nível AA.", "A movement where the path matters, such as swiping sideways. It and two-finger gestures, such as pinching, fall under 2.5.1, level A. When dragging, only the start and end count: that's 2.5.7, level AA.")],
    [classificar(L("Que saída simples serve para cada gesto?", "Which simple way works for each gesture?"),
        [("b", L("Botões de mover", "Move buttons")), ("c", L("Digitar o valor", "Type the value")), ("z", L("Botões + e −", "+ and − buttons"))],
        [(L("Arrastar cartões para outra coluna", "Dragging cards to another column"), "b"), (L("Pinçar o mapa para aproximar", "Pinching the map to zoom in"), "z"),
         (L("Deslizar um controle até o preço exato de 1.250", "Sliding a control to the exact price of 1,250"), "c"), (L("Arrastar músicas para mudar a ordem da lista", "Dragging songs to change the playlist order"), "b")],
        L("A saída simples fica **ao lado** do gesto. Quem gosta de arrastar continua arrastando.", "The simple way sits **next to** the gesture, not in its place. People who like dragging keep dragging."),
        dicas("O que a pessoa quer no fim: uma ordem, um número ou um tamanho?", "What does the person want in the end: an order, a number or a size?", "Preço exato se escreve.", "You write an exact price.")),
     corrigir(L("A lista de compras: dê tamanho aos botões e uma forma de reordenar sem arrastar", "The shopping list: give the buttons some size, and a way to reorder without dragging"),
        """<h1>[[Lista de compras|Shopping list]]</h1>
<ul>
  <li draggable="true">[[Manga|Mango]]
    <button class="x" aria-label="[[Excluir manga|Delete mango]]" onclick="excluir()">×</button></li>
  <li draggable="true">[[Figo|Fig]]
    <button class="x" aria-label="[[Excluir figo|Delete fig]]" onclick="excluir()">×</button></li>
</ul>
<p role="status" id="av"></p>""", """li { padding: 6px 0; }
button { border: 1px solid #22324f; background: #fff; }
.x {
  width: 14px;
  height: 14px;
  padding: 0;
  line-height: 1;
}""",
        [troca(L("Alvos de 32 × 32 pixels", "32 × 32 pixel targets"), ("width: 14px;\n  height: 14px;", "width: 32px;\n  height: 32px;", "css")),
         troca(L("Aumentar só a letra do × para 24 px", "Only make the × 24 px big"), ("line-height: 1;", "line-height: 1;\n  font-size: 24px;", "css"), certa=False, porque=L("O desenho cresceu e a área de toque continua com 14 pixels.", "The drawing grew, and the touch area is still 14 pixels.")),
         troca(L("Um botão “Descer” na manga e um “Subir” no figo", "A “Move down” button on mango and a “Move up” one on fig"), ("""[[Manga|Mango]]
""", """[[Manga|Mango]]
    <button class="mv" onclick="descer()">[[Descer manga|Move mango down]]</button>
"""), ("""[[Figo|Fig]]
""", """[[Figo|Fig]]
    <button class="mv" onclick="subir()">[[Subir figo|Move fig up]]</button>
"""), ("", ".mv { min-height: 32px; padding: 4px 10px; }", "css")),
         troca(L("Um texto: “arraste devagar para reordenar”", "A text: “drag slowly to reorder”"), ("<ul>", "<p>[[Arraste devagar para reordenar.|Drag slowly to reorder.]]</p>\n<ul>"), certa=False, porque=L("Instrução não conserta tremor.", "Instructions don't fix a tremor."))],
        [ve(L("Todo botão tem pelo menos 24 × 24", "Every button is at least 24 × 24"), alvo=alvo("button")),
         tec(L("Dá para mudar a ordem sem arrastar", "You can change the order without dragging"), tarefa=[["clicar", alvo("button", "descer|subir|baixo|cima|down|up", rot=L("Descer ou Subir", "Move up or down"))]], entao=[{"ouve": B("[[posição|position]]")}]),
         lei(L("Nenhum botão ficou sem nome", "No button was left without a name"), True, nomes=alvo("button"))],
        L("O nome diz **qual** item se move: “Descer manga”. Na lista de botões do leitor de tela, quatro “Descer” iguais não ajudam. E o aviso conta onde o item foi parar.", "The name says **which** item moves: “Move mango down”. In a screen reader's list of buttons, four identical “Move down”s don't help. And the message says where the item ended up."),
        dicas("No CSS, compare `width` e `height` do botão com o mínimo de 24.", "In the CSS, compare the button's `width` and `height` with the minimum of 24.", "Reordenar pede botões: um por movimento.", "Reordering needs buttons: one per move."),
        acoes={"descer": "avisar('av', '[[Manga na posição 2 de 2.|Mango in position 2 of 2.]]')", "subir": "avisar('av', '[[Figo na posição 1 de 2.|Fig in position 1 of 2.]]')", "excluir": "avisar('av', '[[Item excluído.|Item deleted.]]')"})],
    escolha(L("O preço com desconto só aparece ao passar o mouse sobre o produto. Qual conserto atende mais gente?", "The discounted price only shows when you hover over the product. Which fix helps the most people?"),
        [o("Mostrar o preço também quando o produto recebe foco", "Show the price when the product gets focus, too", "Resolve o teclado. No celular não há mouse nem foco para chamar o preço.", "It solves the keyboard. On a phone there's no mouse or focus to bring the price up."),
         o("Deixar o preço sempre visível, sem depender de mouse nem de foco", "Keep the price always visible, with no need for mouse or focus"),
         o("Mostrar o preço por cinco segundos quando a página abre", "Show the price for five seconds when the page opens", "Quem lê devagar, ou ampliado, perde.", "Slow readers and magnifier users miss it.")],
        L("Informação de que a pessoa precisa para decidir não deveria depender de gesto nenhum. Serve a quem usa toque, teclado, ampliador e a quem está com pressa.", "Information people need to decide shouldn't depend on any gesture. It works for touch, keyboard and magnifier users, and for anyone in a hurry."),
        dicas("Pense no Caio, no celular e no ampliador ao mesmo tempo.", "Think of Caio, a phone and a magnifier at once.", "Precisa mesmo esconder?", "Does it need hiding at all?")),
    L("Alvo de 24 no mínimo. Todo gesto tem uma saída com toques simples. O que importa fica à vista.", "24 is the minimum target. Every gesture has a way out with single taps. What matters stays in view."),
    [escolha(L("Um quadro de tarefas só funciona arrastando. Qual critério da WCAG 2.2 ele descumpre?", "A task board only works by dragging. Which WCAG 2.2 criterion does it fail?"),
        [o("2.5.8, Tamanho do alvo, porque o cartão é pequeno", "2.5.8, Target Size, because the card is small", "O cartão pode até ser grande. O problema é o gesto.", "The card may well be large. The problem is the gesture."),
         o("2.5.7, Movimentos de arrastar", "2.5.7, Dragging Movements"),
         o("1.4.13, Conteúdo em hover ou foco, porque o cartão segue o mouse", "1.4.13, Content on Hover or Focus, because the card follows the mouse", "Esse trata do que aparece ao passar o mouse.", "That one is about what shows up on hover.")],
        L("É nível AA: quem diz seguir a WCAG 2.2 AA precisa oferecer a alternativa.", "It's level AA: anyone claiming WCAG 2.2 AA has to offer the alternative."),
        dicas("O nome do critério diz o gesto.", "The criterion's name says the gesture.", "Arrastar.", "Dragging."))]))

# ================= 05 Etiquetas =================
FIG = {"ponte": ("ponte", L("Uma ponte de tábuas sobre um rio, quebrada no meio, com uma placa de desvio apontando para a direita.", "A plank bridge over a river, broken in the middle, with a detour sign pointing right.")),
       "feira": ("feira", L("Banca de feira com toldo listrado e três caixas de frutas: mangas, figos e uvas.", "A market stall with a striped awning and three crates of fruit: mangoes, figs and grapes.")),
       "folhas": ("folhas", L("Uma faixa de folhas de papel, usada como enfeite entre dois textos.", "A strip of paper leaves, used as an ornament between two texts.")),
       "grafico": (L("grafico", "chart"), L("Gráfico de barras de visitantes por dia: terça 40, quarta 45, quinta 50, sexta 60, sábado 180.", "Bar chart of visitors per day: Tuesday 40, Wednesday 45, Thursday 50, Friday 60, Saturday 180.")),
       "logo": ("logo", L("Símbolo da loja Lume: uma mariposa dentro de um círculo.", "The Lume shop symbol: a moth inside a circle."))}
M.append(missao("m05a", L("O que a imagem está fazendo ali", "What the image is doing there"), "iris",
    L("“IMG_4471.jpg.” É o que eu ouço quando ninguém escreve nada. E quando escrevem demais, ouço “imagem de uma linda foto colorida mostrando”. Me diga o que a foto está fazendo na página. Se não estiver fazendo nada, me deixe passar.",
      "“IMG_4471.jpg.” That's what I hear when nobody writes anything. And when they write too much, I hear “image of a beautiful colour photo showing”. Tell me what the picture is doing on the page. If it isn't doing anything, let me through."),
    L("O **texto alternativo** (`alt`) ocupa o lugar da imagem. Antes de escrever, pergunte: o que se perderia se ela sumisse?\n- **Informa**: diga a informação, curta. “Ponte quebrada, desvio pela direita.”\n- **É um botão ou link**: diga o que ele faz. O desenho não importa.\n- **Enfeita**, ou repete o texto ao lado: `alt=\"\"`, vazio de propósito. O leitor de tela passa direto.\nSem o atributo `alt`, muitos leitores dizem o nome do arquivo. E “imagem de” sobra: o papel já é anunciado.",
      "**Alternative text** (`alt`) takes the image's place. Before writing, ask: what would be lost if it vanished?\n- **It informs**: give the information, briefly. “Broken bridge, detour to the right.”\n- **It's a button or link**: say what it does, not what it looks like.\n- **It decorates**, or repeats the text beside it: `alt=\"\"`, empty on purpose. The screen reader moves on.\nWithout an `alt` attribute, many readers say the file name. And “image of” is extra: the role is already announced."),
    [T("alt vazio", "Empty alt", "`alt=\"\"`. Diz ao leitor de tela que a imagem é decorativa. É diferente de não ter `alt`.", "`alt=\"\"`. Tells the screen reader the image is decorative. It's different from having no `alt`."),
     T("Contexto", "Context", "O que está em volta da imagem. A mesma foto pede textos diferentes em páginas diferentes.", "What's around the image. The same photo needs different text on different pages.")],
    [campos(L("Três imagens do site de trânsito e da feira. Escolha o `alt` de cada uma", "Three images from the traffic and market pages. Choose the `alt` for each"),
        [item(L("Aviso de trânsito: “Situação da ponte”", "Traffic notice: “Bridge status”"),
            [o("Ponte quebrada no meio. Desvio pela direita.", "Bridge broken in the middle. Detour to the right."),
             o("Foto de uma ponte de madeira em cima de um rio azul muito bonito", "Photo of a wooden bridge over a very beautiful blue river", "Descreve a cena e esquece a notícia: dá para passar?", "It describes the scene and misses the news: can you cross?"),
             o("Ponte", "Bridge", "Curto, mas não diz que ela quebrou.", "Short, but it doesn't say it's broken.")], *FIG["ponte"]),
         item(L("Enfeite entre dois textos", "An ornament between two texts"),
            [o("Faixa decorativa de folhas verdes de papel recortado", "Decorative strip of green cut-paper leaves", "É verdade, e não serve para nada a quem está lendo a notícia.", "True, and of no use to someone reading the news."),
             o("alt vazio", "empty alt"),
             o("Nenhum atributo alt, porque é só um enfeite", "No alt attribute, since it's only an ornament", "Sem o atributo, muitos leitores dizem o nome do arquivo.", "Without the attribute, many readers say the file name.")], *FIG["folhas"]),
         item(L("Página da feira, ao lado de “Frutas da semana: manga, figo e uva”", "Market page, next to “Fruit of the week: mango, fig and grape”"),
            [o("Manga, figo e uva", "Mango, fig and grape", "O texto ao lado acabou de dizer isso. A Íris ouviria duas vezes.", "The text beside it just said so. Íris would hear it twice."),
             o("Uma banca com toldo listrado, três caixas de madeira e várias frutas maduras", "A stall with a striped awning, three wooden crates and several ripe fruits", "Muito detalhe para uma informação que já está no texto.", "A lot of detail for information that's already in the text."),
             o("alt vazio: o texto já diz quais são", "empty alt: the text already says which")], *FIG["feira"])],
        L("Três imagens, três respostas: informar, calar e não repetir. Quem decide é o papel da imagem na página. Se a foto da banca estivesse sozinha, ela precisaria de texto.", "Three images, three answers: inform, stay quiet and don't repeat. What decides is the image's job on the page. If the stall photo stood alone, it would need text."),
        dicas("Tape a imagem com a mão. O que falta?", "Cover the image with your hand. What's missing?", "Se não falta nada, o alt fica vazio.", "If nothing is missing, the alt stays empty.")),
     escrever(L("Agora escreva você o `alt` da ponte, para a página “Posso atravessar hoje?”", "Now you write the bridge's `alt`, for the page “Can I cross today?”"),
        [(L("Texto alternativo", "Alternative text"),
            [prova(L("Diz que a ponte está quebrada ou fechada", "Says the bridge is broken or closed"), tem=L(r"quebrad|fechad|interditad|bloquead|ca[íi]|desab|partid|interromp|rompid|danificad|sem passagem", r"broken|closed|collaps|blocked|damaged|fallen|split|down\b|out of"), sem=L(r"n[ãa]o est[áa] (quebrad|fechad|interditad|bloquead|ca[íi]d)", r"(not|n.t) (broken|closed|blocked|damaged)"), porque=L("Falta a resposta à pergunta da página: dá para atravessar?", "The page's question isn't answered: can you cross?")),
             prova(L("Diz para onde é o desvio", "Says where the detour goes"), tem=L(r"direita", r"right"), porque=L("A placa de desvio também informa. Para que lado ela aponta?", "The detour sign informs too. Which way does it point?")),
             prova(L("Não começa com “imagem de” ou “foto de”", "Doesn't start with “image of” or “photo of”"), sem=L(r"^\s*(uma? )?(imagem|foto|figura|fotografia|ilustra)", r"^\s*(an? )?(image|photo|picture|figure|illustration)"), porque=L("O leitor de tela já anuncia que é uma imagem.", "The screen reader already announces it's an image.")),
             prova(L("Tem até 120 caracteres", "Is up to 120 characters long"), max=120, min=12)])],
        [L("Ponte quebrada no meio. Desvio pela direita.", "Bridge broken in the middle. Detour to the right.")],
        L("Quem ouve decide o caminho na hora. O jogo confere só as informações, e outras frases boas também passam: releia a sua em voz alta.", "Listeners can choose their route at once. The game only checks the information, and other good sentences pass too: read yours out loud."),
        dicas("Responda à pergunta do título da página.", "Answer the question in the page title.", "Duas informações: o estado da ponte e o lado do desvio.", "Two pieces of information: the bridge's state and the side of the detour."),
        contexto=figura(*FIG["ponte"]))],
    escolha(L("A mesma foto da ponte quebrada aparece numa página à venda, como quadro: “Ponte velha, papel recortado, 30 × 20 cm”. O que o `alt` deve dizer agora?", "The same broken bridge picture is now for sale as artwork: “Old bridge, cut paper, 30 × 20 cm”. What should the `alt` say now?"),
        [o("O mesmo texto de antes, porque a imagem é a mesma", "The same text as before, since it's the same image", "Aqui ninguém quer atravessar. A pessoa quer saber como é o quadro.", "No one wants to cross here. People want to know what the artwork looks like."),
         o("Nada: quadros são decoração, e decoração leva alt vazio", "Nothing: artwork is decoration, and decoration gets empty alt", "Nesta página, o quadro é o produto.", "On this page, the artwork is the product."),
         o("Como é a obra: cores, cena e relevo", "What the piece is like: colours, scene and relief")],
        L("O texto alternativo depende do que a pessoa veio fazer. No trânsito, informação. Na loja, aparência.", "Alternative text depends on what people came to do. In traffic, information. In the shop, appearance."),
        dicas("O que a pessoa veio fazer nesta página?", "What did people come to this page to do?", "Quem compra um quadro quer imaginar como ele é.", "Someone buying artwork wants to picture it.")),
    L("Escreva o que a imagem faz na página. Se ela não faz nada, `alt=\"\"`.", "Write what the image does on the page. If it does nothing, `alt=\"\"`."),
    [escolha(L("Qual é a diferença entre `alt=\"\"` e não pôr `alt`?", "What's the difference between `alt=\"\"` and no `alt` at all?"),
        [o("Vazio manda passar direto; sem ele, pode sair o nome do arquivo", "Empty says skip it; without it, you may hear the file name"), o("Nenhuma: nos dois casos a imagem é ignorada pelos leitores de tela", "None: in both cases screen readers ignore the image", "Sem o atributo, o leitor não sabe se é enfeite ou esquecimento.", "Without the attribute, the reader can't tell ornament from oversight."), o("O vazio é um erro de validação, e a falta do atributo é permitida", "Empty is a validation error, and leaving it out is allowed", "É o contrário.", "It's the other way round.")],
        L("Vazio é uma decisão. Ausente é uma dúvida.", "Empty is a decision. Missing is a question."),
        dicas("Um é decisão, o outro é esquecimento.", "One is a decision, the other an oversight.", "O que se ouve sem `alt`?", "What do you hear without `alt`?"))]))

M.append(missao("m05b", L("Botão, botão, link, clique aqui", "Button, button, link, click here"), "iris",
    L("Peço a lista de links da página. “Leia mais. Leia mais. Leia mais. Clique aqui.” Peço a de botões. “Botão. Botão. X.” É como entrar num prédio em que todas as portas dizem “porta”.",
      "I ask for the page's list of links. “Read more. Read more. Read more. Click here.” I ask for the buttons. “Button. Button. X.” It's like walking into a building where every door says “door”."),
    L("Quem navega por listas ouve o nome **fora do lugar**, sem a frase em volta. Por isso:\n- **Botão de ícone** precisa de um nome que diga a ação: “Buscar”, e não “lupa”. O desenho leva `aria-hidden=\"true\"`.\n- **Link** diz para onde vai. “Leia mais” repetido três vezes não diz.\n- Quando há texto visível, o nome **contém** esse texto (2.5.3).\n- Nome e papel se completam: “Fechar, botão”. Escrever “botão fechar” faz ouvir “botão” duas vezes.\nEm 2026, 46,3% das páginas iniciais mais visitadas tinham link vazio, e 30,6%, botão vazio (WebAIM).",
      "People navigating by lists hear the name **out of place**, without the sentence around it. So:\n- An **icon button** needs a name that says the action: “Search”, not “magnifier”. The drawing gets `aria-hidden=\"true\"`.\n- A **link** says where it goes. “Read more” three times over doesn't.\n- When there's visible text, the name **contains** it (2.5.3).\n- Name and role complete each other: “Close, button”. Writing “close button” makes you hear “button” twice.\nIn 2026, 46.3% of the most visited home pages had empty links, and 30.6% had empty buttons (WebAIM)."),
    [T("aria-label", "aria-label", "Nome que só a tecnologia assistiva recebe. Toma o lugar do texto do elemento.", "A name only assistive technology gets. It takes the place of the element's text."),
     T("aria-hidden", "aria-hidden", "`aria-hidden=\"true\"` tira um pedaço da leitura. Nunca use no que recebe foco.", "`aria-hidden=\"true\"` takes a piece out of the reading. Never use it on anything that gets focus.")],
    [corrigir(L("Dê nome às três portas da barra de ferramentas", "Name the three doors in the toolbar"),
        """<h1>[[Minhas receitas|My recipes]]</h1>
<button onclick="buscar()"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#22324f" stroke-width="2.5"><circle cx="10" cy="10" r="6"/><path d="M15 15l6 6"/></svg></button>
<button onclick="imprimir()" title="print_2"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#22324f" stroke-width="2.5"><path d="M6 9V3h12v6M6 17H3V9h18v8h-3M7 14h10v7H7z"/></svg></button>
<a href="#"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#22324f" stroke-width="2.5"><path d="M3 11l9-8 9 8M6 9v12h12V9"/></svg></a>""", """button, a {
  display: inline-block;
  padding: 10px;
  border: 1px solid #22324f;
  background: #fff;
}
svg { display: block; }""",
        [troca(L("`aria-label`: “Lupa”, “Impressora” e “Casinha”", "`aria-label`: “Magnifier”, “Printer” and “Little house”"), ('<button onclick="buscar()">', '<button onclick="buscar()" aria-label="[[Lupa|Magnifier]]">'), ('title="print_2"', 'aria-label="[[Impressora|Printer]]"'), ('<a href="#">', '<a href="#" aria-label="[[Casinha|Little house]]">'), certa=False, porque=L("São os nomes dos desenhos. A Íris quer saber o que acontece se ela apertar.", "Those are the drawings' names. Íris wants to know what happens if she presses.")),
         troca(L("`aria-label` com a ação: “Buscar”, “Imprimir” e “Início”", "`aria-label` with the action: “Search”, “Print” and “Home”"), ('<button onclick="buscar()">', '<button onclick="buscar()" aria-label="[[Buscar|Search]]">'), ('title="print_2"', 'aria-label="[[Imprimir|Print]]"'), ('<a href="#">', '<a href="#" aria-label="[[Início|Home]]">')),
         troca(L("Pôr `aria-hidden=\"true\"` nos três, para a leitura não tropeçar neles", "Add `aria-hidden=\"true\"` to all three, so the reading doesn't trip on them"), ('<button onclick="buscar()">', '<button onclick="buscar()" aria-hidden="true">'), ('title="print_2"', 'aria-hidden="true"'), ('<a href="#">', '<a href="#" aria-hidden="true">'), certa=False, porque=L("Agora a Íris não ouve, mas o Tab ainda para neles. Fica um vazio que recebe foco.", "Now Íris can't hear them, but Tab still stops there. It's a gap that takes focus."))],
        [lei(L("Há um botão de buscar", "There's a search button"), existe=alvo("button", "[[busca|pesquisa|procura|search|find]]".replace("[[", "").replace("]]", ""), rot=L("Buscar", "Search"))),
         lei(L("Há um botão de imprimir", "There's a print button"), existe=alvo("button", "imprimir|impress[aã]o|^print( |$)", rot=L("Imprimir", "Print"))),
         lei(L("O link da casa diz para onde vai", "The house link says where it goes"), existe=alvo("link", "in[ií]cio|inicial|home|start", rot=L("Início", "Home"))),
         tec(L("O botão de buscar busca, e o de imprimir imprime", "The search button searches, and the print button prints"), True, tarefa=[["clicar", alvo("button", "busca|pesquisa|procura|search|find", rot=L("Buscar", "Search"))], ["clicar", alvo("button", "imprimir|impress[aã]o|^print( |$)", rot=L("Imprimir", "Print"))]], entao=[{"fezEmOrdem": ["buscar", "imprimir"]}]),
         tec(L("As três paradas continuam no Tab", "All three stops are still in the Tab queue"), True, ordem=[L("busca|pesquisa|procura|lupa|sem nome|^$", "search|find|magnifier|no name|^$")])],
        L("O `title` virava o nome, e dizia “print_2”. E repare: um texto visível ao lado do ícone resolveria para todo mundo, inclusive para quem não reconhece o desenho.", "The `title` became the name, and said “print_2”. And notice: visible text next to the icon would solve it for everyone, including people who don't recognise the drawing."),
        dicas("Na Leitura, ouça os três.", "In Reading, listen to all three.", "O nome é o verbo: o que o botão faz.", "The name is the verb: what the button does."),
        acoes={"buscar": "focar('x')", "imprimir": "focar('x')"}, comeca="leitura", sem_css=True),
     corrigir(L("As notícias: faça cada link dizer para onde vai, mesmo fora do lugar", "The news: make each link say where it goes, even out of place"),
        """<h1>[[Notícias|News]]</h1>
<h2>[[Ponte fecha na terça|Bridge closes Tuesday]]</h2>
<p>[[O desvio é pela direita.|Take the detour on the right.]] <a href="#">[[Leia mais|Read more]]</a></p>
<h2>[[Feira abre mais cedo|Market opens earlier]]</h2>
<p>[[As bancas abrem às 7h.|Stalls open at 7 am.]] <a href="#">[[Leia mais|Read more]]</a></p>
<p>[[Para ver a agenda completa,|For the full calendar,]] <a href="#">[[clique aqui|click here]]</a>.</p>""", "",
        [troca(L("Trocar “Leia mais” pelo assunto: “Ver o desvio da ponte” e “Ver os horários da feira”", "Replace “Read more” with the subject: “See the bridge detour” and “See the market hours”"), ("[[O desvio é pela direita.|Take the detour on the right.]] <a href=\"#\">[[Leia mais|Read more]]</a>", "[[O desvio é pela direita.|Take the detour on the right.]] <a href=\"#\">[[Ver o desvio da ponte|See the bridge detour]]</a>"), ("[[As bancas abrem às 7h.|Stalls open at 7 am.]] <a href=\"#\">[[Leia mais|Read more]]</a>", "[[As bancas abrem às 7h.|Stalls open at 7 am.]] <a href=\"#\">[[Ver os horários da feira|See the market hours]]</a>")),
         troca(L("Aumentar e sublinhar os “Leia mais”", "Make the “Read more” links bigger and underlined"), ("", "a { font-size: 20px; text-decoration: underline; }", "css"), certa=False, porque=L("Ficaram mais fáceis de ver e continuam iguais na lista de links.", "Easier to see, and still identical in the list of links.")),
         troca(L("Fazer o próprio assunto virar o link: “Veja a agenda completa”", "Make the subject itself the link: “See the full calendar”"), ('[[Para ver a agenda completa,|For the full calendar,]] <a href="#">[[clique aqui|click here]]</a>.', '<a href="#">[[Veja a agenda completa|See the full calendar]]</a>.')),
         troca(L("`aria-label=\"Link 1\"` e `aria-label=\"Link 2\"`", "`aria-label=\"Link 1\"` and `aria-label=\"Link 2\"`"), ("[[O desvio é pela direita.|Take the detour on the right.]] <a href=\"#\">", "[[O desvio é pela direita.|Take the detour on the right.]] <a href=\"#\" aria-label=\"Link 1\">"), ("[[As bancas abrem às 7h.|Stalls open at 7 am.]] <a href=\"#\">", "[[As bancas abrem às 7h.|Stalls open at 7 am.]] <a href=\"#\" aria-label=\"Link 2\">"), certa=False, porque=L("São diferentes, e nenhum diz para onde vai. A voz também perde o texto visível.", "They're different, and neither says where it goes. Voice control loses the visible text, too."))],
        [lei(L("Nenhum link com nome vago", "No vaguely named links"), nomes=alvo("link"), vago=L(r"^(leia|saiba|ver|veja) mais$|clique|^aqui$|^link", r"^(read|see|learn) more$|click|^here$|^link")),
         lei(L("Um link fala da ponte ou do desvio", "One link mentions the bridge or the detour"), existe=alvo("link", L("ponte|desvio", "bridge|detour"), rot=L("ponte ou desvio", "bridge or detour"))),
         lei(L("Um link fala da feira", "One link mentions the market"), existe=alvo("link", "[[feira|market]]")),
         lei(L("Um link fala da agenda", "One link mentions the calendar"), existe=alvo("link", "[[agenda|calendar]]")),
         lei(L("Os títulos continuam lá", "The headings are still there"), True, titulos=[1, 2, 2])],
        L("Agora a lista de links é um índice. “Clique aqui” ainda tem outro defeito: nem todo mundo clica.", "Now the list of links is a table of contents. “Click here” has another flaw: not everyone clicks."),
        dicas("Use “Só controles” na Leitura: é a lista que a Íris ouve.", "Use “Controls only” in Reading: that's the list Íris hears.", "Três links, três destinos diferentes no nome.", "Three links, three different destinations in the name."), comeca="leitura")],
    escolha(L("O botão mostra “Comprar”. Há dez produtos, e a equipe quer diferenciar os dez botões para quem ouve. Qual `aria-label` funciona também para a voz do Caio?", "The button shows “Buy”. There are ten products, and the team wants listeners to tell the ten buttons apart. Which `aria-label` also works for Caio's voice?"),
        [o("“Adicionar manga ao carrinho”", "“Add mango to cart”", "Quem diz “clicar em Comprar” não é atendido: a palavra saiu do nome.", "Someone saying “click Buy” gets nothing: the word left the name."),
         o("“Comprar manga”", "“Buy mango”"),
         o("“Botão de compra do produto manga, 1 de 10”", "“Purchase button for the product mango, 1 of 10”", "Repete “botão”, e “comprar” não está lá.", "It repeats “button”, and “buy” isn't there.")],
        L("O nome começa pelo texto visível e acrescenta o que falta. Funciona para quem ouve e para quem fala.", "The name starts with the visible text and adds what's missing. It works for listeners and speakers."),
        dicas("A voz procura a palavra que está escrita no botão.", "Voice looks for the word written on the button.", "Texto visível primeiro, detalhe depois.", "Visible text first, detail after.")),
    L("O nome diz a ação ou o destino, faz sentido sozinho e contém o que está escrito.", "The name says the action or destination, makes sense on its own and contains what's written."),
    [escolha(L("Qual nome serve para um botão que só tem o desenho de um ×, numa janela?", "Which name works for a button that only has a × drawing, in a dialog?"),
        [o("“X”", "“X”", "É a letra. Não diz a ação.", "That's the letter. It doesn't say the action."), o("“Botão para fechar esta janela”", "“Button to close this window”", "“Botão” já é dito pelo papel.", "The role already says “button”."), o("“Fechar”", "“Close”")],
        L("A leitura completa: “Fechar, botão”.", "The reading completes it: “Close, button”."),
        dicas("O papel já é anunciado.", "The role is already announced.", "Só o verbo.", "Just the verb."))]))

M.append(missao("m05c", L("Um gráfico de mil palavras", "A chart worth a thousand words"), "iris",
    L("“Gráfico.” Foi o alt inteiro do relatório de visitas. Eu programo relatórios, sei o que tem num gráfico: uma conclusão e uns números. Me dê os dois e eu trabalho igual a todo mundo.",
      "“Chart.” That was the whole alt in the visitor report. I program reports, I know what's in a chart: a conclusion and some numbers. Give me both and I'll work like everyone else."),
    L("Imagem complexa pede **duas partes**:\n- **alt curto**, com o que é e a conclusão: “Visitantes por dia: sábado tem o triplo de sexta”.\n- **Os dados perto**, em texto ou tabela, visíveis para todos. Ajuda quem ouve, quem amplia, quem quer copiar um número.\nE há o caso do **logo com link**: a imagem é a única coisa dentro do `<a>`, então o `alt` dela vira o nome do link. Diga o destino.",
      "Complex images need **two parts**:\n- A **short alt**, with what it is and the conclusion: “Visitors per day: Saturday has triple Friday's”.\n- **The data nearby**, as text or a table, visible to everyone. It helps listeners, magnifier users and anyone who wants to copy a number.\nThen there's the **linked logo**: the image is the only thing inside the `<a>`, so its `alt` becomes the link's name. Say the destination."),
    [T("Imagem complexa", "Complex image", "Gráfico, mapa, diagrama: tem mais informação do que cabe num alt.", "Chart, map, diagram: it holds more information than an alt can."),
     T("figcaption", "figcaption", "Legenda ligada a uma `<figure>`. Visível para todos.", "A caption tied to a `<figure>`. Visible to everyone.")],
    [numero(L("Antes de descrever, leia o gráfico. Quantas vezes o público de **sábado** é maior que o de **sexta**?", "Before you describe it, read the chart. How many times bigger is **Saturday's** audience than **Friday's**?"), 3,
        L("180 ÷ 60 = 3. “Sábado tem o triplo de sexta” é a conclusão: cabe no alt. Os cinco números vão para a tabela.", "180 ÷ 60 = 3. “Saturday has triple Friday's” is the conclusion: it fits in the alt. All five numbers go in the table."),
        dicas("Ache os dois valores na descrição da figura ou nas barras.", "Find both values in the figure's description or on the bars.", "180 dividido por 60.", "180 divided by 60."), contexto=figura(*FIG["grafico"]), unidade="×", rotulo=L("Quantas vezes", "How many times")),
     corrigir(L("Conserte a página do relatório: o gráfico, o logo com link e o enfeite", "Fix the report page: the chart, the linked logo and the ornament"),
        """<a href="#"><img src="img/pagina/logo.webp" width="60" alt="[[mariposa|moth]]"></a>
<h1>[[Visitas da semana|Visits this week]]</h1>
<img src="img/pagina/folhas.webp" width="240" alt="[[folhas|leaves]]">
<p><img src="img/pagina/[[grafico|chart]].webp" width="330" alt="[[Gráfico|Chart]]"></p>""", "td, th { border: 1px solid #777; padding: 6px 12px; text-align: left; }",
        [troca(L("O logo leva o destino: “Loja Lume, página inicial”", "The logo gets its destination: “Lume shop, home page”"), ('alt="[[mariposa|moth]]"', 'alt="[[Loja Lume, página inicial|Lume shop, home page]]"')),
         troca(L("O logo fica com `alt` vazio, como todo desenho", "The logo gets an empty `alt`, like any drawing"), ('alt="[[mariposa|moth]]"', 'alt=""'), certa=False, porque=L("O logo é a única coisa dentro do link. Com alt vazio, o link fica sem nome.", "The logo is the only thing inside the link. With an empty alt, the link has no name.")),
         troca(L("O enfeite de folhas fica com `alt` vazio", "The leaf ornament gets an empty `alt`"), ('alt="[[folhas|leaves]]"', 'alt=""')),
         troca(L("O gráfico leva a conclusão no `alt`, e os números viram uma tabela", "The chart gets its conclusion in the `alt`, and the numbers become a table"), ('alt="[[Gráfico|Chart]]"></p>', """alt="[[Visitantes por dia: sábado tem o triplo de sexta|Visitors per day: Saturday has triple Friday's]]"></p>
<table>
  <tr><th scope="col">[[Dia|Day]]</th><th scope="col">[[Visitantes|Visitors]]</th></tr>
  <tr><th scope="row">[[Terça|Tuesday]]</th><td>40</td></tr>
  <tr><th scope="row">[[Quarta|Wednesday]]</th><td>45</td></tr>
  <tr><th scope="row">[[Quinta|Thursday]]</th><td>50</td></tr>
  <tr><th scope="row">[[Sexta|Friday]]</th><td>60</td></tr>
  <tr><th scope="row">[[Sábado|Saturday]]</th><td>180</td></tr>
</table>""")),
         troca(L("O gráfico leva todos os números no `alt`, um atrás do outro", "The chart gets every number in its `alt`, one after another"), ('alt="[[Gráfico|Chart]]"', 'alt="[[Gráfico de barras azuis com terça 40, quarta 45, quinta 50, sexta 60 e sábado 180 visitantes, feito no programa de relatórios da loja|Blue bar chart with Tuesday 40, Wednesday 45, Thursday 50, Friday 60 and Saturday 180 visitors, made in the shop reporting program]]"'), certa=False, porque=L("Um alt não dá para percorrer: quem perde um número ouve tudo de novo. E falta a conclusão.", "You can't move around inside an alt: miss one number and you hear it all again. And the conclusion is missing."))],
        [lei(L("O link do logo diz para onde vai", "The logo link says where it goes"), existe=alvo("link", "in[ií]cio|inicial|home|lume", rot=L("página inicial", "home page"))),
         lei(L("O enfeite não é mais lido", "The ornament is no longer read"), decorativa='img[src*="folhas"]'),
         lei(L("O alt do gráfico traz a conclusão sobre sábado", "The chart's alt carries the conclusion about Saturday"), existe=alvo("img", "s[áa]bado|saturday", rot=L("sábado", "Saturday"))),
         lei(L("Cada número se lê com o dia dele", "Each number is read with its day"), le=L(r"sexta\D{0,30}\b60\b|\b60\b\D{0,25}sexta", r"friday\D{0,30}\b60\b|\b60\b\D{0,25}friday")),
         ve(L("Os números aparecem para todo mundo", "The numbers are visible to everyone"), texto=L(r"\b45\b[\s\S]*\b180\b", r"\b45\b[\s\S]*\b180\b")),
         amp(L("Cabe na tela ampliada", "It fits the zoomed screen"), True, refluxo=True)],
        L("A tabela não é um favor escondido para a Íris. Fica à vista, e o Lume passou a copiar os números dela.", "The table isn't a hidden favour for Íris. It's in plain view, and Lume now copies numbers from it."),
        dicas("São três imagens com três funções: levar, enfeitar e informar.", "Three images, three jobs: take you somewhere, decorate and inform.", "O alt é curto. Os números precisam de um lugar onde se possa andar.", "The alt is short. Numbers need a place you can move around in."), comeca="leitura", sem_css=True)],
    escolha(L("A página de endereço tem só um mapa em imagem. Qual alternativa deixa a Íris chegar lá?", "The address page only has a map, as an image. Which alternative gets Íris there?"),
        [o("`alt=\"Mapa do bairro com a localização da loja marcada em vermelho\"`", "`alt=\"Neighbourhood map with the shop location marked in red\"`", "Diz que a resposta existe, mas não diz qual é.", "It says the answer exists, but doesn't say what it is."),
         o("Um link para baixar o mapa em alta resolução e ampliar à vontade", "A link to download the map in high resolution and zoom in freely", "Ajuda quem amplia. Quem não enxerga fica na mesma.", "It helps people who magnify. People who can't see are where they were."),
         o("O endereço e o caminho em texto na página, com ponto de ônibus e referência", "The address and directions as text on the page, with the bus stop and a landmark")],
        L("“Rua do Jatobá, 40. Saindo do metrô, duas quadras à direita.” Serve para a Íris, para quem está dirigindo e para quem vai copiar o endereço no aplicativo.", "“40 Jatobá Street. From the station, two blocks to the right.” It works for Íris, for drivers and for anyone pasting the address into an app."),
        dicas("O que a pessoa quer do mapa?", "What do people want from the map?", "Dê a resposta que a pessoa buscava no desenho.", "Give the answer, not a description of the drawing.")),
    L("Imagem complexa: conclusão no alt, dados em texto à vista. Imagem dentro de link: o alt é o destino.", "Complex image: conclusion in the alt, data as visible text. Image inside a link: the alt is the destination."),
    [escolha(L("Uma imagem de lupa está sozinha dentro de um `<button>`. O que vai no `alt`?", "A magnifier image sits alone inside a `<button>`. What goes in the `alt`?"),
        [o("“Buscar”", "“Search”"), o("Nada, porque ícones são sempre decorativos", "Nothing, since icons are always decorative", "Aqui o ícone é o único conteúdo do botão.", "Here the icon is the button's only content."), o("“Ícone de lupa cinza com cabo para a direita”", "“Grey magnifier icon with its handle to the right”", "Descreve o desenho. Falta a ação.", "It describes the drawing. The action is missing.")],
        L("O `alt` da imagem vira o nome do botão.", "The image's `alt` becomes the button's name."),
        dicas("De onde o botão tira o nome?", "Where does the button get its name?", "Diga o que ele faz.", "Say what it does."))]))

# ================= 06 Balcão =================
M.append(missao("m06a", L("O rótulo que some", "The label that vanishes"), "mel",
    L("Comecei a preencher a matrícula, o telefone tocou, voltei. Três campos com coisas escritas e nenhum me dizia o que era o quê. O nome do campo estava **dentro** dele, em cinza, e sumiu quando digitei. Apaguei tudo para descobrir.",
      "I started the enrolment form, the phone rang, I came back. Three fields with things written in them, and none told me what was what. The field's name was **inside** it, in grey, and vanished when I typed. I deleted everything to find out."),
    L("Todo campo tem um **rótulo** que fica: `<label for=\"…\">` apontando para o `id`. Clicar no rótulo leva ao campo, e quem ouve sabe o que preencher.\n- O `placeholder` é um exemplo que some. Não substitui o rótulo.\n- Perguntas de escolha precisam do nome do **grupo**: `<fieldset>` com `<legend>`.\n- `autocomplete` diz ao navegador o que é o campo (`name`, `email`, `bday`). Ele preenche sozinho (critério 1.3.5), e poupa a memória da Mel e a pata do Caio.\nEm 2026, 51% das páginas iniciais analisadas pela WebAIM tinham campo sem rótulo.",
      "Every field has a **label** that stays: `<label for=\"…\">` pointing to its `id`. Clicking the label goes to the field, and listeners know what to fill in.\n- A `placeholder` is an example that vanishes. It doesn't replace the label.\n- Choice questions need the name of the **group**: `<fieldset>` with `<legend>`.\n- `autocomplete` tells the browser what the field is (`name`, `email`, `bday`). It fills itself in (1.3.5), and spares Mel's memory and Caio's paw.\nIn 2026, 51% of the home pages WebAIM tested had unlabelled fields."),
    [T("Rótulo", "Label", "`<label>`: o nome do campo, sempre à vista e ligado a ele no código.", "`<label>`: the field's name, always in view and tied to it in the code."),
     T("autocomplete", "autocomplete", "Atributo que identifica o dado pessoal que o campo pede, para o navegador preencher.", "An attribute that identifies which personal detail the field asks for, so the browser can fill it in.")],
    [corrigir(L("Conserte a matrícula: rótulos que ficam, pergunta com nome e preenchimento automático", "Fix the enrolment form: labels that stay, a named question and autofill"),
        """<h1>[[Matrícula|Enrolment]]</h1>
<form onsubmit="enviar()">
  <p><input id="nome" placeholder="[[Nome completo|Full name]]"></p>
  <p>[[E-mail|Email]]<br><input id="email" type="email"></p>
  <p>[[Turno das aulas|Class time]]</p>
  <label><input type="radio" name="t"> [[Manhã|Morning]]</label>
  <label><input type="radio" name="t"> [[Noite|Evening]]</label>
  <p><button>[[Enviar|Submit]]</button></p>
</form>""", """input { padding: 8px; border: 1px solid #5d6b80; }
fieldset { border: 0; padding: 0; }""",
        [troca(L("`<label>` ligado ao nome e ao e-mail, à vista", "A visible `<label>` tied to the name and email"), ('<p><input id="nome" placeholder="[[Nome completo|Full name]]"></p>', '<p><label for="nome">[[Nome completo|Full name]]</label><br><input id="nome"></p>'), ('<p>[[E-mail|Email]]<br><input', '<p><label for="email">[[E-mail|Email]]</label><br><input')),
         troca(L("Escurecer o texto de exemplo (`placeholder`)", "Darken the example text (`placeholder`)"), ("", "::placeholder { color: #1c222d; }", "css"), certa=False, porque=L("Ele continua sumindo na primeira letra.", "It still vanishes at the first letter.")),
         troca(L("O turno vira `<fieldset>` com `<legend>`", "The class time becomes a `<fieldset>` with a `<legend>`"), ('<p>[[Turno das aulas|Class time]]</p>', '<fieldset><legend>[[Turno das aulas|Class time]]</legend>'), ('[[Noite|Evening]]</label>', '[[Noite|Evening]]</label>\n  </fieldset>')),
         troca(L("`autocomplete=\"name\"` e `autocomplete=\"email\"`", "`autocomplete=\"name\"` and `autocomplete=\"email\"`"), ('<input id="nome"', '<input autocomplete="name" id="nome"'), ('<input id="email"', '<input autocomplete="email" id="email"'))],
        [ve(L("“Nome completo” fica à vista, fora do campo", "“Full name” stays in view, outside the field"), texto=["label, form p", B("[[Nome completo|Full name]]")]),
         lei(L("O campo do nome se chama “Nome completo”, com rótulo de verdade", "The name field is called “Full name”, with a real label"), existe=alvo("textbox", "[[nome|name]]", rot=L("Nome completo", "Full name"), rotulo=True)),
         lei(L("O campo do e-mail tem nome", "The email field has a name"), existe=alvo("textbox", "[[e-?mail|e-?mail]]", rot=L("E-mail", "Email"))),
         lei(L("As opções pertencem à pergunta “Turno das aulas”", "The options belong to the question “Class time”"), existe=alvo(["group", "radiogroup"], "[[turno|class time]]", rot=L("Turno das aulas", "Class time"))),
         tec(L("O navegador sabe preencher o nome e o e-mail", "The browser can fill in the name and the email"), preenche=[[alvo("textbox", "[[nome|name]]"), "name"], [alvo("textbox", "e-?mail"), "email"]], porque=L("Falta `autocomplete` nos dois campos.", "`autocomplete` is missing on both fields.")),
         ve(L("O contorno dos campos se vê", "The field outlines are visible"), True, contrasteBorda="input")],
        L("No e-mail, o texto estava ao lado, mas solto: quem ouvia recebia só “campo de texto”. Com o `<label>`, clicar na palavra também leva ao campo, e o alvo do Caio cresce.", "For the email, the text was next to it but loose: listeners only got “edit text”. With a `<label>`, clicking the word also goes to the field, and Caio's target grows."),
        dicas("Na Leitura, ouça os quatro campos. Quais dizem o que pedem?", "In Reading, listen to the four fields. Which say what they're asking?", "“Manhã, botão de opção.” Manhã do quê? Falta o grupo.", "“Morning, radio button.” Morning of what? The group is missing."),
        acoes={"enviar": "focar('nome')"}, comeca="leitura"),
     campos(L("Qual valor de `autocomplete` vai em cada campo?", "Which `autocomplete` value goes in each field?"),
        [item(L("Celular com DDD", "Mobile with area code"), [o("`tel`", "`tel`"), o("`phone`", "`phone`", "Parece certo, mas não está na lista do HTML: o navegador ignora.", "It looks right, but it isn't in the HTML list: browsers ignore it."), o("`off`", "`off`", "Desliga justamente a ajuda.", "That turns the help off.")]),
         item(L("Data de nascimento", "Date of birth"), [o("`date`", "`date`", "`date` é tipo de campo (`type`).", "`date` is a field `type`, not the detail."), o("`bday`", "`bday`"), o("`age`", "`age`", "Não existe na lista.", "It isn't on the list.")]),
         item(L("Criar uma senha nova", "Creating a new password"), [o("`current-password`", "`current-password`", "Esse é para entrar. Aqui a senha ainda não existe.", "That's for signing in. Here the password doesn't exist yet."), o("`off`, por segurança", "`off`, for safety", "Atrapalha o gerenciador de senhas, que cria senhas melhores que as nossas.", "That gets in the way of password managers, which create better passwords than we do."), o("`new-password`", "`new-password`")])],
        L("Os valores são uma lista fechada do HTML. Com `new-password`, o gerenciador oferece criar uma senha forte e guardá-la.", "The values are a closed list in HTML. With `new-password`, the manager offers to create a strong one and save it."),
        dicas("São palavras de uma lista fixa, curtas e em inglês.", "They're words from a fixed list, short ones.", "`bday` vem de “birthday”.", "`bday` comes from “birthday”."))],
    escolha(L("O Lume diz que rótulo em cima do campo ocupa espaço e pede para deixar só o `placeholder`. Que resposta ajuda a decidir?", "Lume says labels above the fields take up space, and asks to keep only the `placeholder`. Which answer helps decide?"),
        [o("“O rótulo some quando a pessoa começa a digitar, e ela perde a pergunta.”", "“The label vanishes when people start typing, and they lose the question.”"),
         o("“A norma proíbe usar `placeholder` em formulários.”", "“The standard forbids `placeholder` in forms.”", "Não proíbe. Como exemplo, ao lado de um rótulo, ele serve.", "It doesn't. As an example next to a label, it's fine."),
         o("“Os leitores de tela não conseguem ler `placeholder` em nenhum navegador.”", "“Screen readers can't read `placeholder` in any browser.”", "Vários leem. Se o argumento for falso, a conversa acaba quando alguém testar.", "Several do. If the argument is false, the talk ends as soon as someone tests it.")],
        L("É um problema que o Lume vê em dez segundos: peça que ele preencha três campos, saia e volte. Dá para ganhar espaço de outro jeito, com menos campos.", "It's a problem Lume can see in ten seconds: ask him to fill in three fields, leave and come back. There's another way to save space: fewer fields."),
        dicas("Duas respostas dizem coisas que não são verdade.", "Two answers say things that aren't true.", "O que aconteceu com a Mel?", "What happened to Mel?")),
    L("Rótulo que fica, grupo com nome e `autocomplete` no que é da pessoa.", "A label that stays, a named group and `autocomplete` for personal details."),
    [escolha(L("Duas caixas perguntam “Sim” e “Não” na tela. A Íris ouve “Sim, botão de opção”. O que falta?", "Two options on screen say “Yes” and “No”. Íris hears “Yes, radio button”. What's missing?"),
        [o("Um `aria-label=\"Opção sim\"` em cada caixa", "An `aria-label=\"Option yes\"` on each option", "Ela já sabe que é a opção “sim”. Sim para quê?", "She already knows it's “yes”. Yes to what?"), o("O `<legend>` com a pergunta", "The `<legend>` with the question"), o("Um `placeholder` com a pergunta", "A `placeholder` with the question", "Botão de opção não tem `placeholder`.", "Radio buttons have no `placeholder`.")],
        L("Ao entrar no grupo ela ouve a pergunta, e depois as opções.", "On entering the group she hears the question, then the options."),
        dicas("Qual é a pergunta?", "What's the question?", "O grupo precisa de nome.", "The group needs a name."))]))

M.append(missao("m06b", L("“Erro no formulário”", "“Form error”"), "mel",
    L("Enviei. A página piscou, voltou, e lá no alto apareceu: “Erro no formulário”. Qual erro? Em qual dos nove campos? Um deles estava com a borda vermelha, dizem. Mandei de novo. “Erro no formulário.”",
      "I submitted it. The page blinked, came back, and up at the top it said: “Form error”. Which error? In which of the nine fields? One of them had a red border, I'm told. I sent it again. “Form error.”"),
    L("Um erro bem contado tem três partes:\n- **Onde**: a mensagem fica junto do campo, ligada por `aria-describedby`. Quem chega no campo ouve o erro.\n- **O quê**: em texto (3.3.1), e não só em vermelho. `aria-invalid=\"true\"` marca o campo.\n- **Como sair**: diga o que escrever (3.3.3). “Informe o CEP com 8 números.”\nAo enviar, leve o **foco** ao primeiro campo com erro. E não apague o que a pessoa já digitou.",
      "A well-told error has three parts:\n- **Where**: the message sits by the field, tied with `aria-describedby`. Whoever lands on the field hears the error.\n- **What**: in text (3.3.1), not just in red. `aria-invalid=\"true\"` marks the field.\n- **How to get out**: say what to write (3.3.3). “Enter the postcode with 8 digits.”\nOn submit, move **focus** to the first field with an error. And don't wipe what people already typed."),
    [T("aria-describedby", "aria-describedby", "Liga um campo a um texto que o explica. É lido depois do nome.", "Ties a field to a text that explains it. It's read after the name."),
     T("aria-invalid", "aria-invalid", "Diz que o valor do campo não foi aceito.", "Says the field's value wasn't accepted.")],
    [corrigir(L("Ao enviar sem CEP, leve a pessoa ao campo e faça o erro ser ouvido ali", "When it's sent without a postcode, take people to the field and make the error heard there"),
        """<h1>[[Entrega|Delivery]]</h1>
<p id="geral" class="erro" hidden></p>
<form onsubmit="enviar()">
  <label for="cep">[[CEP|Postcode]]</label><br>
  <input id="cep" autocomplete="postal-code"><br>
  <span id="erro-cep" class="erro" hidden></span>
  <p><button>[[Continuar|Continue]]</button></p>
</form>""", """.erro { color: #b3261e; }
input { padding: 8px; border: 1px solid #5d6b80; }""",
        [troca(L("Escrever a mensagem junto do campo: “Informe o CEP com 8 números”", "Write the message by the field: “Enter the postcode with 8 digits”"), ('onsubmit="enviar()"', "onsubmit=\"avisar('erro-cep', '[[Informe o CEP com 8 números.|Enter the postcode with 8 digits.]]')\"")),
         troca(L("Aumentar a letra de “Erro no formulário”", "Make “Form error” bigger"), ("", "#geral { font-size: 26px; }", "css"), certa=False, porque=L("Mais alto e tão vago quanto antes.", "Louder, and just as vague.")),
         troca(L("Ligar a mensagem ao campo com `aria-describedby` e marcar `aria-invalid`", "Tie the message to the field with `aria-describedby` and mark `aria-invalid`"), ('<input id="cep"', '<input id="cep" aria-describedby="erro-cep"'), ("<form onsubmit=\"", "<form onsubmit=\"atributo('cep', 'aria-invalid', 'true'); ")),
         troca(L("Levar o foco ao campo", "Move focus to the field"), ("<form onsubmit=\"", "<form onsubmit=\"focar('cep'); "))],
        [tec(L("Ao enviar, o foco vai para o CEP", "On submit, focus goes to the postcode"), tarefa=[["ate", alvo("button")], ["Enter"]], entao=[{"foco": "#cep"}]),
         ve(L("A mensagem aparece perto do campo e diz o que escrever", "The message shows by the field and says what to write"), tarefa=[["clicar", alvo("button")]], entao=[{"diz": ["#erro-cep", L(r"inform|digit|escrev|preench|coloque|us[ea]\b|\b8\b|oito|00000", r"enter|type|write|fill|use\b|digit|\b8\b|eight|00000")]}]),
         lei(L("Ao chegar no campo, ouve-se a instrução", "On reaching the field, you hear the instruction"), tarefa=[["clicar", alvo("button")], ["marco"], ["ate", "#cep"]], entao=[{"estado": ["#cep", "aria-invalid", "true"]}]),
         lei(L("A mensagem está ligada ao campo", "The message is tied to the field"), atributo=["#cep", ["aria-describedby", "aria-errormessage"], "erro-cep"]),
         lei(L("O campo não chega marcado com erro", "The field doesn't arrive marked as wrong"), True, nao='#cep[aria-invalid="true"]')],
        L("Agora se ouve o campo, “valor inválido” e, em seguida, o que escrever ali. Tudo de uma vez, no lugar onde se resolve. O `aria-describedby` pode ficar sempre no HTML: enquanto a mensagem está vazia, nada é lido.", "Now you hear the field, “invalid entry” and then what to type there. All at once, in the place where you solve it. `aria-describedby` can stay in the HTML: while the message is empty, nothing is read."),
        dicas("Envie a página na Leitura e veja o que se ouve.", "Submit the page in Reading and see what you hear.", "Três coisas: mensagem no lugar, ligação com o campo e foco.", "Three things: message in place, tie to the field and focus."),
        acoes={"enviar": "avisar('geral', '[[Erro no formulário|Form error]]')"}, comeca="teclado"),
     escrever(L("Reescreva as duas mensagens para a Mel conseguir sair do erro", "Rewrite both messages so Mel can get out of the error"),
        [(L("A data foi escrita como “3 de maio”, e o sistema só aceita 03/05/2027. Hoje a tela diz: “Formato inválido”", "The date was typed as “3rd of May”, and the system only accepts 03/05/2027. The screen says: “Invalid format”"),
            [prova(L("Fala da data", "Mentions the date"), tem=L(r"data|dia", r"date|day")), prova(L("Mostra um exemplo ou a forma pedida", "Shows an example or the format"), tem=r"\d{1,2}\s*[/-]\s*\d{1,2}\s*[/-]\s*\d{4}|dd\s*/\s*mm\s*/\s*a{4}|dd\s*/\s*mm\s*/\s*y{4}", porque=L("Um exemplo vale mais que a palavra “formato”: 03/05/2027.", "An example beats the word “format”: day/month/year, 03/05/2027.")), prova(L("Sem “inválido” nem culpa", "No “invalid” and no blame"), sem=L(r"inv[áa]lid|voc[êe] errou|incorret", r"invalid|you (made|got|entered).*(wrong|mistake)|incorrect"), porque=L("“Inválido” diz que deu errado, e a pessoa já sabe.", "“Invalid” says it went wrong, and people already know that.")), prova(L("Até 100 caracteres", "Up to 100 characters"), max=100)]),
         (L("O arquivo tem 9 MB, e o limite é 5 MB. Hoje a tela diz: “Falha no envio (código 413)”", "The file is 9 MB, and the limit is 5 MB. The screen says: “Upload failed (code 413)”"),
            [prova(L("Diz o limite", "Says the limit"), tem=r"5\s*mb|5\s*mega"), prova(L("Diz o que fazer agora", "Says what to do now"), tem=L(r"envie|escolha|use|diminua|reduza|comprima|mande|troque|anexe|tente|selecione|divida", r"send|choose|use|shrink|reduce|compress|pick|try|attach|upload|select|split"), porque=L("Falta o próximo passo: mandar outro arquivo, reduzir…", "The next step is missing: send another file, reduce it…")), prova(L("Sem código de erro", "No error code"), sem=r"413|c[óo]digo|code"), prova(L("Até 120 caracteres", "Up to 120 characters"), max=120)])],
        [L("Escreva a data com números, assim: 03/05/2027.", "Write the date as day/month/year, like this: 03/05/2027."), L("O arquivo tem 9 MB e o limite é 5 MB. Envie um arquivo menor.", "The file is 9 MB and the limit is 5 MB. Send a smaller file.")],
        L("Ainda melhor: aceitar “3 de maio”. Toda mensagem de erro que o sistema consegue evitar é uma barreira a menos.", "Better still: accept “3rd of May”. Every error message the system can avoid is one barrier fewer."),
        dicas("Exemplo na primeira, limite e próximo passo na segunda.", "An example in the first, limit and next step in the second.", "Leia em voz alta: dá para agir depois de ouvir?", "Read it out loud: can you act after hearing it?"))],
    escolha(L("São nove campos, e quatro estão com erro. Qual resposta orienta melhor?", "There are nine fields, and four have errors. Which response guides people best?"),
        [o("Mostrar um erro por vez, para não assustar", "Show one error at a time, so as not to scare people", "A pessoa envia quatro vezes. Na terceira, desiste.", "People submit four times. By the third, they give up."),
         o("Limpar os quatro campos, para a pessoa recomeçar sem confusão", "Clear the four fields, so people start over without confusion", "Apagar o que foi digitado pune quem tem mais dificuldade para digitar.", "Wiping what was typed punishes those who find typing hardest."),
         o("Um resumo no alto, com link para cada erro", "A summary at the top, with a link to each error")],
        L("O foco vai para o resumo: “4 campos precisam de atenção”. Cada item leva ao campo, e a mensagem também está lá.", "Focus goes to the summary: “4 fields need attention”. Each item leads to its field, and the message is there as well."),
        dicas("Quantas vezes a pessoa vai enviar em cada caso?", "How many times will people submit in each case?", "Mostrar tudo de uma vez e dar caminho.", "Show it all at once and give a path.")),
    L("Diga onde, o quê e como sair. Ligue a mensagem ao campo e leve o foco até lá.", "Say where, what and how to get out. Tie the message to the field and take focus there."),
    [escolha(L("O campo ficou com borda vermelha e mais nada. Quem fica sem saber do erro?", "The field got a red border and nothing else. Who doesn't learn about the error?"),
        [o("Só quem usa leitor de tela", "Only screen reader users", "Tem mais gente: pense em quem não distingue o vermelho.", "There are more: think of people who can't tell red."),
         o("Quem ouve, e quem não distingue o vermelho", "Listeners, and people who can't tell red"),
         o("Ninguém, porque borda vermelha é uma convenção conhecida", "No one, because a red border is a known convention", "Convenção de cor só serve para quem percebe a cor.", "A colour convention only works for people who perceive it.")],
        L("E quem percebe a cor ainda não sabe o que corrigir.", "And people who do see it still don't know what to fix."),
        dicas("Lembre do mundo Tinta.", "Remember the Ink world.", "Cor sozinha não informa.", "Colour alone doesn't inform."))]))

M.append(missao("m06c", L("Seu tempo acabou", "Your time is up"), "caio",
    L("Digito com um dedo só. No passo 3 da matrícula, um relógio zerou e a página jogou fora o que eu fiz em quinze minutos. Entrei de novo: “digite as letras tortas”. Depois: “repita o endereço”. Eu já disse o endereço. Duas vezes.",
      "I type with one finger. On step 3 of the enrolment, a clock hit zero and the page threw away fifteen minutes of my work. I signed in again: “type the wobbly letters”. Then: “repeat your address”. I've told you my address. Twice."),
    L("Formulário longo cansa por três lados:\n- **Tempo** (2.2.1): se há limite, avise antes e deixe estender com um gesto simples. Melhor: guarde o que foi digitado.\n- **Memória no login** (3.3.8, nova): nada de exigir decorar, transcrever ou resolver enigma sem alternativa. Deixe colar a senha e usar o gerenciador, ou ofereça um código, um link por e-mail ou uma chave de acesso.\n- **Repetição** (3.3.7, nova): o que a pessoa já informou no mesmo processo vem preenchido ou pode ser escolhido.\nEm compromisso legal ou compra, deixe revisar antes de confirmar (3.3.4).",
      "Long forms wear people out in three ways:\n- **Time** (2.2.1): if there's a limit, warn beforehand and let people extend it with a simple action. Better: save what was typed.\n- **Memory at login** (3.3.8, new): don't require memorising, transcribing or puzzle-solving without an alternative. Allow pasting and password managers, or offer a code, an email link or a passkey.\n- **Repetition** (3.3.7, new): what people already gave in the same process comes filled in, or can be picked.\nFor legal commitments and purchases, let people review before confirming (3.3.4)."),
    [T("Teste de função cognitiva", "Cognitive function test", "Lembrar uma senha, copiar caracteres, resolver uma conta ou um quebra-cabeça para entrar.", "Remembering a password, copying characters, solving a sum or a puzzle in order to sign in."),
     T("Chave de acesso (passkey)", "Passkey", "Jeito de entrar pelo desbloqueio do aparelho, sem senha para lembrar.", "A way to sign in by unlocking your device, with no password to remember.")],
    [classificar(L("Estas formas de entrar exigem esforço de memória ou transcrição, sem ajuda?", "Do these ways of signing in demand memory or transcription, with no help?"),
        [("s", L("Exige: é barreira", "They do: a barrier")), ("n", L("Não exige", "They don't"))],
        [(L("Campo de senha que bloqueia o colar", "A password field that blocks pasting"), "s"), (L("Link de entrada enviado por e-mail", "A sign-in link sent by email"), "n"),
         (L("Código por SMS que só pode ser digitado, um número por caixinha, sem colar", "An SMS code that must be typed, one digit per box, no pasting"), "s"), (L("Chave de acesso do próprio celular", "The phone's own passkey"), "n"),
         (L("Copiar as letras tortas de uma imagem", "Copying wobbly letters from an image"), "s"), (L("Senha que o gerenciador preenche", "A password the manager fills in"), "n")],
        L("A senha em si não é o problema. A barreira é impedir que uma ferramenta lembre dela pela pessoa.", "The password itself isn't the problem. The barrier is stopping a tool from remembering it for you."),
        dicas("Pergunte: a pessoa precisa lembrar ou copiar algo de cabeça?", "Ask: does the person have to remember or copy something by hand?", "Colar e preencher sozinho resolvem.", "Pasting and autofill solve it.")),
     corrigir(L("Conserte a entrada e o tempo: deixe colar a senha e dê mais tempo antes de a sessão cair", "Fix login and time: allow pasting the password and give more time before the session ends"),
        """<h1>[[Entrar|Sign in]]</h1>
<label for="email">[[E-mail|Email]]</label><br>
<input id="email" autocomplete="username"><br>
<label for="senha">[[Senha|Password]]</label><br>
<input id="senha" type="password" autocomplete="off" onpaste="return false"><br>
<p><button>[[Entrar|Sign in]]</button></p>
<p id="tempo" role="alert">[[Sua sessão termina em 20 segundos.|Your session ends in 20 seconds.]]</p>""", "input { padding: 8px; border: 1px solid #5d6b80; }",
        [troca(L("Trocar “20 segundos” por “10 segundos”, para ser mais direto", "Change “20 seconds” to “10 seconds”, to be more direct"), ("20 s", "10 s"), certa=False, porque=L("Menos tempo ainda.", "Even less time.")),
         troca(L("Tirar o `onpaste` e usar `autocomplete=\"current-password\"`", "Remove `onpaste` and use `autocomplete=\"current-password\"`"), (' autocomplete="off" onpaste="return false"', ' autocomplete="current-password"')),
         troca(L("Um botão “Continuar conectado” junto do aviso", "A “Stay signed in” button next to the warning"), ("20 segundos.|Your session ends in 20 seconds.]]</p>".replace("20 segundos.|Your session ends in 20 seconds.]]</p>", "[[Sua sessão termina em 20 segundos.|Your session ends in 20 seconds.]]</p>"), "[[Sua sessão termina em 20 segundos.|Your session ends in 20 seconds.]]</p>\n<button onclick=\"estender()\">[[Continuar conectado|Stay signed in]]</button>")),
         troca(L("Mostrar o relógio em contagem regressiva, maior", "Show a bigger countdown clock"), ("", "#tempo { font-size: 30px; color: #b3261e; }", "css"), certa=False, porque=L("Pressa não ajuda a digitar.", "Hurry doesn't help anyone type."))],
        [tec(L("A senha pode ser colada", "The password can be pasted"), colar=True),
         tec(L("O gerenciador reconhece o campo", "The manager recognises the field"), atributo=["#senha", "autocomplete", "current-password"]),
         tec(L("Um botão estende o tempo, e o aviso confirma", "A button extends the time, and the message confirms it"), tarefa=[["clicar", alvo("button", "continu|mais tempo|estend|mante|renov|ficar|mais 30|stay|keep|more time|extend|renew|30 more", rot=L("Continuar conectado", "Stay signed in"))]], entao=[{"ouve": B("[[mais 30 minutos|30 more minutes]]")}]),
         lei(L("O aviso de tempo continua sendo anunciado", "The time warning is still announced"), True, anunciado="#tempo")],
        L("A regra pede pelo menos 20 segundos para responder ao aviso. O melhor é guardar o formulário: se a sessão cair, a pessoa volta ao mesmo ponto.", "The rule asks for at least 20 seconds to answer the warning. Best of all is saving the form: if the session ends, people come back to the same spot."),
        dicas("Um atributo impede colar. Outro manda o navegador não ajudar.", "One attribute blocks pasting. Another tells the browser not to help.", "O aviso fala do tempo, mas não oferece saída.", "The warning mentions the time but offers no way out."),
        acoes={"estender": "avisar('tempo', '[[Pronto: você tem mais 30 minutos.|Done: you have 30 more minutes.]]')"})],
    corrigir(L("Página nova: o pagamento da matrícula. Tire as três barreiras que você já conhece deste mundo", "New page: paying for the enrolment. Remove the three barriers you already know from this world"),
        """<h1>[[Endereço da cobrança|Billing address]]</h1>
<form onsubmit="pagar()">
  <p>[[Você informou no passo 1: Rua do Jatobá, 40|You gave this in step 1: 40 Jatobá Street]]</p>
  <input id="rua" placeholder="[[Digite a rua de novo|Type the street again]]">
  <p id="erro" class="erro" hidden></p>
  <p><button>[[Pagar 80 moedas|Pay 80 coins]]</button></p>
</form>""", "input { padding: 8px; width: 260px; max-width: 100%; border: 1px solid #5d6b80; }\n.erro { color: #b3261e; }",
        [troca(L("Dar rótulo e trazer a rua já preenchida", "Add a label and bring the street already filled in"), ('<input id="rua" placeholder="[[Digite a rua de novo|Type the street again]]">', '<label for="rua">[[Rua e número|Street and number]]</label><br>\n  <input id="rua" value="[[Rua do Jatobá, 40|40 Jatobá Street]]">')),
         troca(L("Trocar o `placeholder` por “Digite a rua de novo, por favor”", "Change the `placeholder` to “Please type the street again”"), ("[[Digite a rua de novo|Type the street again]]", "[[Digite a rua de novo, por favor|Please type the street again]]"), certa=False, porque=L("Com educação, continua repetindo.", "Politely, it's still repetition.")),
         troca(L("Mostrar um resumo e pedir confirmação antes de cobrar", "Show a summary and ask for confirmation before charging"), ('<button>[[Pagar 80 moedas|Pay 80 coins]]</button>', '<button>[[Revisar o pedido|Review the order]]</button>'), ("</form>", "</form>\n<dialog id=\"resumo\" aria-labelledby=\"rt\">\n  <h2 id=\"rt\">[[Confira antes de pagar|Check before you pay]]</h2>\n  <p>[[Matrícula: 80 moedas. Rua do Jatobá, 40.|Enrolment: 80 coins. 40 Jatobá Street.]]</p>\n  <button onclick=\"fechar('resumo')\">[[Voltar e corrigir|Go back and fix]]</button>\n  <button onclick=\"cobrar()\">[[Pagar 80 moedas|Pay 80 coins]]</button>\n</dialog>"), ('onsubmit="pagar()"', "onsubmit=\"abrir('resumo')\""))],
        [lei(L("O campo tem nome próprio", "The field has its own name"), existe=alvo("textbox", "[[rua|street]]", rotulo=True, rot=L("Rua", "Street"))),
         tec(L("A rua já vem preenchida", "The street comes filled in"), atributo=["#rua", "value", "Jatob"]),
         tec(L("O primeiro botão não cobra: mostra o resumo", "The first button doesn't charge: it shows the summary"), tarefa=[["clicar", "form button"]], entao=[{"naoFez": "cobrar"}, {"naoFez": "pagar"}, {"ve": "dialog"}, {"ve": alvo("button", "pagar|cobrar|confirm|pay|charge", em="dialog button, dialog input")}]),
         tec(L("Dá para voltar e corrigir com Esc", "You can go back and fix with Esc"), tarefa=[["ate", "form button"], ["Enter"], ["Escape"]], entao=[{"naoVe": "dialog"}, {"foco": "form button"}])],
        L("Rótulo que fica, dado que não se repete e chance de revisar. Se algo der errado no pagamento, a pessoa descobre antes do extrato.", "A label that stays, data that isn't repeated and a chance to review. If something's wrong with the payment, people find out before, not on the bank statement."),
        dicas("Compare o que a página já sabe com o que ela pede.", "Compare what the page already knows with what it asks for.", "O que acontece se a pessoa apertar Enter sem querer?", "What happens if someone presses Enter by accident?"),
        acoes={"pagar": "avisar('erro', '[[Cobrado.|Charged.]]')", "cobrar": "fechar('resumo')"}, comeca="leitura"),
    L("Guarde o que a pessoa fez, não repita perguntas, deixe colar a senha e mostre o resumo antes de cobrar.", "Save what people did, don't repeat questions, allow pasting passwords and show a summary before charging."),
    [escolha(L("O banco quer desconectar após 5 minutos sem uso, por segurança. O que é preciso oferecer?", "The bank wants to sign people out after 5 idle minutes, for security. What does it need to offer?"),
        [o("Nada, porque segurança está fora das regras de acessibilidade", "Nothing, since security is outside accessibility rules", "Não está. Dá para ter as duas coisas.", "It isn't. You can have both."),
         o("Um aviso com a hora exata em que a sessão vai cair, no rodapé", "A note with the exact time the session will end, in the footer", "Informa, mas não deixa continuar.", "It informs, but doesn't let people carry on."),
         o("Um aviso com tempo de responder e um botão simples para continuar", "A warning with time to respond and a simple button to continue")],
        L("E guardar o que estava digitado, para a pessoa voltar ao mesmo ponto depois de entrar.", "And save what was typed, so people return to the same spot after signing in."),
        dicas("O limite pode existir. O que falta?", "The limit may exist. What's missing?", "Aviso e saída.", "A warning and a way out."))], desafio=True))
