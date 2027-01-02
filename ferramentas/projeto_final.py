"""Projeto final: “A gruta aberta”. Dez passos sem dica, três tarefas essenciais e um componente de terceiros."""
from conteudo import *
def op(pt, en, pontos, ppt, pen): return {"texto": L(pt, en), "pontos": pontos, "porque": L(ppt, pen)}
def decisao(tema, dim, enun, opcoes, contexto=None, essencial=False): return {"tema": tema, "dimensao": dim, "enunciado": enun, "opcoes": opcoes, **({"contexto": contexto} if contexto else {}), **({"essencial": True} if essencial else {})}
def bancada(tema, dim, lab, pontos, ok, nao, essencial=False): return {"tema": tema, "dimensao": dim, "enunciado": lab["enunciado"], "lab": lab, "pontos": pontos, "porque_ok": ok, "porque_nao": nao, **({"essencial": True} if essencial else {})}
SEM = [L("", ""), L("", "")]
PROJETO = {
 "id": "projeto-final",
 "titulo": L("A gruta aberta", "The open cave"),
 "cenario": L("A Feira da Gruta vai reabrir com um serviço inteiro na internet: achar uma banca, reservar uma cesta e pagar. Ele foi feito às pressas. Dá para terminar a tarefa, ou só para entrar? Desta vez, quem responde é você.",
              "The Cave Market is reopening with a full online service: find a stall, reserve a basket and pay. It was built in a hurry. Can you finish the task, or just get in? This time, you're the one who answers."),
 "como": L("São dez passos, sem dicas e sem correção na hora.\n- **Três tarefas essenciais**: achar a banca, reservar a cesta e pagar.\n- Nas páginas, use as quatro passagens antes de registrar.\n- No meio do caminho, entra um componente de outra empresa.\n- Para aprovar: 75 de 100, e as três tarefas funcionando. Elas não se compensam com o resto.\nDepois do parecer, dá para refazer só os passos que voltaram.",
           "There are ten steps, with no hints and no instant feedback.\n- **Three essential tasks**: find the stall, reserve the basket and pay.\n- On the pages, use the four passages before you record.\n- Midway, a component from another company comes in.\n- To pass: 75 out of 100, with all three tasks working. The rest can't make up for them.\nAfter the verdict, you can redo just the steps that came back."),
 "minimo": 75,
 "decisoes": [
  decisao(L("O que avaliar", "What to evaluate"), "tarefas", L("Você tem uma tarde para avaliar a Feira antes de abrir. Como definir o que olhar?", "You have one afternoon to evaluate the Market before it opens. How do you decide what to look at?"),
    [op("Passar a ferramenta automática em todas as páginas e resolver a lista do começo ao fim", "Run the automatic tool on every page and work through the list from top to bottom", 1, "Vai limpar muita coisa pequena e pode nunca descobrir que ninguém consegue pagar.", "You'd clear many small things and might never find out that no one can pay."),
     op("Achar a banca, reservar e pagar, do início ao fim, nas quatro passagens", "Find the stall, reserve and pay, start to end, in the four passages", 5, "É o que a pessoa veio fazer. A ferramenta entra junto, como primeiro passo.", "It's what people came to do. The tool comes along, as a first step."),
     op("A página inicial, com muito cuidado, porque é a mais visitada", "The home page, very carefully, since it's the most visited", 1, "É onde todos entram. A pergunta é onde eles param.", "It's where everyone comes in. The question is where they stop.")]),
  bancada(L("Ler os achados", "Reading the findings"), "achados", classificar(L("A equipe anotou seis achados. Separe os que **impedem** uma tarefa dos que **atrasam** e dos que são **falsos**", "The team wrote down six findings. Separate the ones that **block** a task from those that **slow it down** and those that are **false**"),
    [("i", L("Impede", "Blocks")), ("a", L("Atrasa", "Slows down")), ("f", L("Falso", "False"))],
    [(L("“Pagar” é uma `<div>`, e o Tab não chega nela", "“Pay” is a `<div>`, and Tab never reaches it"), "i"), (L("O menu tem 30 links antes do conteúdo e nenhum link de pular", "The menu has 30 links before the content and no skip link"), "a"),
     (L("A imagem de enfeite tem `alt=\"\"`, portanto está sem descrição", "The ornament has `alt=\"\"`, so it's missing a description"), "f"), (L("O campo da data só aceita clique no calendário", "The date field only accepts clicks on the calendar"), "i"),
     (L("O endereço, já dado, precisa ser digitado de novo", "The address, already given, has to be typed again"), "a"), (L("O título usa `<h2>` com letra menor que o `<h3>`, portanto a ordem está errada", "The `<h2>` has smaller text than the `<h3>`, so the order is wrong"), "f")],
    L("", ""), SEM), 10, L("Você separou o que tranca a porta do que só pesa, e não mandou ninguém consertar o que estava certo.", "You separated what locks the door from what only weighs, and sent no one to fix what was right."),
    L("Volte a três perguntas: a pessoa termina? Se termina, com que esforço? E o achado é verdade? `alt` vazio em enfeite está certo, e o tamanho da letra não define o nível.", "Go back to three questions: do people finish? If so, with how much effort? And is the finding true? Empty `alt` on an ornament is right, and text size doesn't set the level.")),
  bancada(L("Achar no código", "Finding it in the code"), "achados", cacar(L("Página da banca. Marque as **quatro** linhas com barreira", "The stall page. Mark the **four** lines with a barrier"), "banca.html",
    """<html lang="[[pt-BR|en]]">
<title>[[Banca da Mel, Feira da Gruta|Mel's stall, Cave Market]]</title>
<h1>[[Banca da Mel|Mel's stall]]</h1>
<img src="feira.webp">
<p style="color: #b9b09c">[[Aberta de quarta a sábado|Open Wednesday to Saturday]]</p>
<img src="folhas.webp" alt="">
<a href="/cesta">[[Reservar uma cesta|Reserve a basket]]</a>
<a href="/mapa"><svg viewBox="0 0 24 24"></svg></a>
<button aria-hidden="true">[[Seguir a banca|Follow the stall]]</button>
<nav aria-label="[[Rodapé|Footer]]"></nav>""", ['src="feira.webp"', "#b9b09c", 'href="/mapa"', 'aria-hidden="true"'], L("", ""), SEM), 10,
    L("Imagem sem `alt`, texto apagado, link sem nome e botão escondido que ainda recebe foco. E você deixou em paz o enfeite com `alt` vazio.", "An image with no `alt`, faded text, an unnamed link and a hidden button that still takes focus. And you left the ornament with empty `alt` alone."),
    L("Eram quatro: a foto sem `alt`, o texto cor de areia no branco, o link que só tem um desenho e o botão com `aria-hidden`, que o Tab ainda alcança em silêncio.", "There were four: the photo with no `alt`, the sand-coloured text on white, the link with only a drawing and the `aria-hidden` button, which Tab still reaches in silence.")),
  bancada(L("Tarefa 1: achar a banca", "Task 1: find the stall"), "consertos", corrigir(L("Página de busca: faça com que dê para achar a banca nas quatro passagens", "The search page: make it possible to find the stall in all four passages"),
    """<div class="t">[[Feira da Gruta|Cave Market]]</div>
<p><input id="q" placeholder="[[Buscar banca|Search stalls]]"></p>
<div class="lista">
  <div class="c"><b class="n">[[Banca da Mel|Mel's stall]]</b><br><span class="s ab"></span> <a href="#">[[ver|see]]</a></div>
  <div class="c"><b class="n">[[Banca do Caio|Caio's stall]]</b><br><span class="s fe"></span> <a href="#">[[ver|see]]</a></div>
</div>""", """.t { font-size: 28px; font-weight: 700; }
input { padding: 8px; border: 1px solid #5d6b80; }
.lista { width: 620px; display: flex; gap: 12px; }
.c { flex: 1; border: 1px solid #22324f; padding: 12px; }
.s { display: inline-block; width: 14px; height: 14px; }
.ab { background: #2c7a3f; }
.fe { background: #b3261e; }""",
    [troca(L("`<h1>` no título e `<h2>` no nome das bancas", "`<h1>` for the title and `<h2>` for the stall names"), ('<div class="t">[[Feira da Gruta|Cave Market]]</div>', '<h1 class="t">[[Feira da Gruta|Cave Market]]</h1>'), ('<b class="n">[[Banca da Mel|Mel\'s stall]]</b><br>', '<h2 class="n">[[Banca da Mel|Mel\'s stall]]</h2>'), ('<b class="n">[[Banca do Caio|Caio\'s stall]]</b><br>', '<h2 class="n">[[Banca do Caio|Caio\'s stall]]</h2>')),
     troca(L("Rótulo à vista no campo de busca", "A visible label on the search field"), ('<input id="q" placeholder="[[Buscar banca|Search stalls]]">', '<label for="q">[[Buscar banca|Search stalls]]</label> <input id="q">')),
     troca(L("Um `title` em cada quadradinho colorido", "A `title` on each coloured square"), ('class="s ab"', 'class="s ab" title="[[verde|green]]"'), ('class="s fe"', 'class="s fe" title="[[vermelho|red]]"'), certa=False),
     troca(L("Escrever “aberta” e “fechada”, e dizer a banca no link", "Write “open” and “closed”, and name the stall in the link"), ('<span class="s ab"></span> <a href="#">[[ver|see]]</a>', '<span class="s ab"></span> [[aberta|open]] <a href="#">[[ver a Banca da Mel|see Mel\'s stall]]</a>'), ('<span class="s fe"></span> <a href="#">[[ver|see]]</a>', '<span class="s fe"></span> [[fechada|closed]] <a href="#">[[ver a Banca do Caio|see Caio\'s stall]]</a>')),
     troca(L("Lista com `max-width` e `flex-wrap`, para virar coluna", "List with `max-width` and `flex-wrap`, so it becomes a column"), ("width: 620px; display: flex;", "max-width: 620px; display: flex; flex-wrap: wrap;", "css"), (".c { flex: 1;", ".c { flex: 1 1 200px;", "css")),
     troca(L("Diminuir a letra para caber", "Shrink the text so it fits"), ("", ".lista { font-size: 9px; }", "css"), certa=False)],
    [lei(L("Título da página e uma banca por título", "A page heading and one heading per stall"), titulos=[1, 2, 2]),
     lei(L("O campo de busca tem nome e rótulo", "The search field has a name and a label"), existe=alvo(["textbox", "searchbox"], "[[banca|stall]]", rotulo=True, rot=L("Buscar banca", "Search stalls"))),
     lei(L("Ouve-se qual banca está fechada", "You hear which stall is closed"), visto=True, le=L("caio.*fechada", "caio.*closed")),
     lei(L("Cada link diz a banca", "Each link names the stall"), existe=alvo("link", "mel")),
     lei(L("Nenhum link diz só “ver”", "No link just says “see”"), nomes=alvo("link"), vago=L("^(ver|ver mais)$", "^(see|see more|view)$")),
     amp(L("As bancas cabem em 320 px", "The stalls fit in 320 px"), refluxo=True),
     ve(L("A letra continua de um tamanho que se lê", "The text stays a readable size"), True, letra="body")], L("", ""), SEM, comeca="visual"), 10,
    L("Títulos, rótulo, palavra no lugar da cor, link com nome e lista que vira coluna. Dá para achar a banca das quatro formas.", "Headings, a label, words in place of colour, named links and a list that becomes a column. The stall can be found in all four ways."),
    L("Alguma passagem ainda não acha a banca. Confira os títulos, o nome do campo, a cor sem palavra, os links iguais e a largura fixa.", "Some passage still can't find the stall. Check the headings, the field's name, the colour without words, the identical links and the fixed width."), True),
  bancada(L("Tarefa 2: reservar a cesta", "Task 2: reserve the basket"), "tarefas", corrigir(L("A reserva: quem usa teclado e quem ouve precisam terminar, e saber que terminaram", "The reservation: keyboard users and listeners must finish, and know they finished"),
    """<h1>[[Reservar cesta|Reserve a basket]]</h1>
<p>[[Tamanho|Size]]</p>
<p><span class="op" onclick="ligar(this)">[[Pequena|Small]]</span> <span class="op" onclick="ligar(this)">[[Grande|Large]]</span></p>
<p><label for="tel">[[Telefone|Phone]]</label><br><input id="tel"></p>
<div class="bt" onclick="reservar()">[[Reservar|Reserve]]</div>
<p id="ok"></p>""", """* { outline: none; }
.op { display: inline-block; border: 1px solid #22324f; padding: 8px 14px; }
.ligado { background: #f1dc9a; }
.bt { display: inline-block; background: #22324f; color: #fff; border: 0; padding: 10px 20px; }
input { padding: 8px; border: 1px solid #5d6b80; }""",
    [troca(L("Opções em `<fieldset>`, com `<input type=\"radio\">` e rótulo", "Options in a `<fieldset>`, with `<input type=\"radio\">` and labels"), ('<p>[[Tamanho|Size]]</p>\n<p><span class="op" onclick="ligar(this)">[[Pequena|Small]]</span> <span class="op" onclick="ligar(this)">[[Grande|Large]]</span></p>', '<fieldset><legend>[[Tamanho|Size]]</legend>\n<label><input type="radio" name="t"> [[Pequena|Small]]</label> <label><input type="radio" name="t"> [[Grande|Large]]</label></fieldset>')),
     troca(L("`tabindex=\"0\"` nas opções e no Reservar", "`tabindex=\"0\"` on the options and on Reserve"), ('<div class="bt"', '<div tabindex="0" class="bt"'), ('<span class="op" onclick="ligar(this)">[[Pequena', '<span tabindex="0" class="op" onclick="ligar(this)">[[Pequena'), ('<span class="op" onclick="ligar(this)">[[Grande', '<span tabindex="0" class="op" onclick="ligar(this)">[[Grande'), certa=False),
     troca(L("Reservar em `<button>`", "Reserve as a `<button>`"), ('<div class="bt" onclick="reservar()">[[Reservar|Reserve]]</div>', '<button class="bt" onclick="reservar()">[[Reservar|Reserve]]</button>')),
     troca(L("Confirmação em `role=\"status\"`", "Confirmation in `role=\"status\"`"), ('<p id="ok">', '<p id="ok" role="status">')),
     troca(L("Apagar a regra `outline: none`", "Delete the `outline: none` rule"), ("* { outline: none; }\n", "", "css"))],
    [tec(L("O tamanho se escolhe pelo teclado", "The size can be chosen by keyboard"), tarefa=[["ate", alvo(["radio", "combobox"], L("pequena|tamanho", "small|size"), rot=L("pequena", "small"))], [" "]], entao=[{"marcado": alvo(["radio", "combobox"], L("pequena|tamanho", "small|size"))}]),
     lei(L("As opções pertencem à pergunta “Tamanho”", "The options belong to the question “Size”"), existe=alvo(["group", "radiogroup", "combobox"], "[[tamanho|size]]")),
     tec(L("O foco aparece em todos os pontos", "Focus shows at every stop"), focoVisivel=True),
     tec(L("Enter reserva, e ouve-se a confirmação", "Enter reserves, and the confirmation is heard"), tarefa=[["ate", alvo("button", "[[reservar|reserve]]")], ["marco"], ["Enter"]], entao=[{"ouve": B("[[cesta reservada|basket reserved]]")}])], L("", ""), SEM,
    acoes={"reservar": "avisar('ok', '[[Cesta reservada para sábado.|Basket reserved for Saturday.]]')"}, comeca="teclado"), 15,
    L("Tab, Espaço, Enter e uma confirmação que se ouve. A reserva termina para todo mundo.", "Tab, Space, Enter and a confirmation you can hear. Everyone can finish the reservation."),
    L("Alguém ainda não termina a reserva. Refaça só com o teclado: dá para escolher o tamanho, ver o foco, acionar Reservar e ouvir que deu certo?", "Someone still can't finish the reservation. Redo it by keyboard alone: can you choose the size, see the focus, press Reserve and hear that it worked?"), True),
  decisao(L("O componente de fora", "The outside component"), "consertos", L("A feira usa um seletor de data de outra empresa. Ele só funciona com o mouse, e o conserto deles sai em três meses. A feira abre na sexta. O que fazer?", "The market uses a date picker from another company. It only works with a mouse, and their fix is three months away. The market opens on Friday. What do you do?"),
    [op("Abrir com o seletor e um telefone para quem não conseguir usar", "Open with the picker and a phone number for those who can't use it", 2, "É uma saída, mas pior: a Mel evita telefone, quem é surdo fica de fora, e há horário de atendimento.", "It's a way out, but a worse one: Mel avoids phones, deaf people are left out, and there are opening hours."),
     op("Abrir com um aviso de que o seletor está em adaptação", "Open with a notice that the picker is being adapted", 0, "O aviso explica a porta trancada. Ela continua trancada.", "The notice explains the locked door. It's still locked."),
     op("Pôr uma lista de datas na página, com o mesmo preço e prazo, e cobrar o conserto com data", "Add a list of dates to the page, same price and deadline, and demand a dated fix", 5, "Todo mundo reserva na sexta, e o fornecedor tem data para cumprir. Talvez a lista fique para sempre.", "Everyone can reserve on Friday, and the supplier has a date to meet. The list may well stay for good.")]),
  bancada(L("Tarefa 3: pagar", "Task 3: pay"), "tarefas", corrigir(L("O pagamento: sem cobrar por engano, com o erro dito no lugar certo", "The payment: no accidental charge, and errors told in the right place"),
    """<h1>[[Pagamento|Payment]]</h1>
<p id="geral" class="e"></p>
<form onsubmit="enviar()">
  <p><label for="ct">[[Número do cartão|Card number]]</label><br><input id="ct" autocomplete="off" onpaste="return false"></p>
  <p id="ect" class="e"></p>
  <p><button>OK</button></p>
</form>""", """.e { color: #b3261e; }
input { padding: 8px; border: 1px solid #5d6b80; }""",
    [troca(L("Aceitar colar e preencher: `autocomplete=\"cc-number\"`", "Allow pasting and autofill: `autocomplete=\"cc-number\"`"), (' autocomplete="off" onpaste="return false"', ' autocomplete="cc-number"')),
     troca(L("O botão diz “Pagar 30 moedas”", "The button says “Pay 30 coins”"), (">OK<", ">[[Pagar 30 moedas|Pay 30 coins]]<")),
     troca(L("O botão diz “Confirmar e prosseguir”", "The button says “Confirm and proceed”"), (">OK<", ">[[Confirmar e prosseguir|Confirm and proceed]]<"), certa=False),
     troca(L("Erro junto do campo, ligado com `aria-describedby`, e foco no campo", "Error by the field, tied with `aria-describedby`, and focus on the field"), ('<input id="ct"', '<input id="ct" aria-describedby="ect"'), ('onsubmit="enviar()"', "onsubmit=\"avisar('ect', '[[Digite os 16 números do cartão.|Type all 16 digits of the card.]]'); atributo('ct', 'aria-invalid', 'true'); focar('ct')\"")),
     troca(L("Erro geral maior, no alto da página", "A bigger general error, at the top of the page"), ("", "#geral { font-size: 24px; }", "css"), certa=False)],
    [tec(L("Dá para colar e preencher o cartão", "The card can be pasted and autofilled"), preenche=[["#ct", "cc-number"]], porque=L("O navegador ainda não sabe que o campo é do cartão.", "The browser still doesn't know this is the card field.")),
     tec(L("Nada bloqueia o colar", "Nothing blocks pasting"), colar=True),
     lei(L("O botão diz quanto vai cobrar", "The button says how much it charges"), existe=alvo("button", r"(pagar|cobrar|pay|charge).*30|30 (moedas|coins)", rot=L("Pagar 30 moedas", "Pay 30 coins"))),
     tec(L("Com erro, o foco vai ao campo, e a instrução é lida ali", "On error, focus goes to the field, and the instruction is read there"), tarefa=[["ate", alvo("button")], ["marco"], ["Enter"]], entao=[{"foco": "#ct"}, {"ouve": L(r"\b16\b|d[ií]gito|n[uú]meros do cart", r"\b16\b|digits?\b")}])], L("", ""), SEM,
    acoes={"enviar": "avisar('geral', '[[Falha 402|Failure 402]]')"}, comeca="teclado"), 15,
    L("A pessoa sabe quanto paga, usa a própria ferramenta para preencher e sai do erro sem caçar nada.", "People know what they're paying, use their own tools to fill it in and get out of errors without hunting."),
    L("O pagamento ainda segura alguém. Veja se dá para colar o número, se o botão diz o valor e se o erro é ouvido no campo, com o foco nele.", "Payment still holds someone back. Check whether the number can be pasted, the button says the amount, and the error is heard at the field, with focus on it."), True),
  bancada(L("O que sobrou", "What was left"), "consertos", corrigir(L("A tela de fim: ela se mexe, foge em 5 segundos e usa a linguagem do sistema. Acalme. A cesta se retira no sábado, das 8h às 12h", "The final screen: it moves, runs away in 5 seconds and speaks system language. Calm it down. The basket is picked up on Saturday, 8 am to noon"),
    """<h1>[[Transação efetivada|Transaction effected]]</h1>
<p class="g">★</p>
<p role="alert">[[Você será redirecionado em 5 segundos.|You will be redirected in 5 seconds.]]</p>
<p>[[A retirada dar-se-á mediante apresentação do código 7731.|Collection shall take place upon presentation of code 7731.]]</p>""", """.g { font-size: 40px; display: inline-block; margin: 0; animation: gira 1s infinite linear; }
@keyframes gira { to { transform: rotate(360deg); } }""",
    [troca(L("“Pagamento feito” e “Mostre o código 7731 na Banca da Mel, sábado, das 8h às 12h”", "“Payment done” and “Show code 7731 at Mel's stall on Saturday, 8 am to noon”"), ("[[Transação efetivada|Transaction effected]]", "[[Pagamento feito|Payment done]]"), ("[[A retirada dar-se-á mediante apresentação do código 7731.|Collection shall take place upon presentation of code 7731.]]", "[[Mostre o código 7731 na Banca da Mel, sábado, das 8h às 12h.|Show code 7731 at Mel's stall on Saturday, 8 am to noon.]]")),
     troca(L("Trocar “5 segundos” por “10 segundos”", "Change “5 seconds” to “10 seconds”"), ("5 s", "10 s"), certa=False),
     troca(L("Tirar o redirecionamento e pôr um link “Voltar à feira”", "Remove the redirect and add a “Back to the market” link"), ('<p role="alert">[[Você será redirecionado em 5 segundos.|You will be redirected in 5 seconds.]]</p>', '<p><a href="#">[[Voltar à feira|Back to the market]]</a></p>')),
     troca(L("A estrela fica parada", "The star stays still"), (" animation: gira 1s infinite linear;", "", "css")),
     troca(L("A estrela gira mais devagar", "The star spins more slowly"), ("gira 1s", "gira 6s", "css"), certa=False)],
    [lei(L("Diz o que fazer com o código, e quando", "Says what to do with the code, and when"), le=L("7731.*s[áa]bado|s[áa]bado.*7731", "7731.*saturday|saturday.*7731")),
     ve(L("Sem palavra de sistema", "No system words"), naoLe=L("efetivad|dar-se-á|mediante", "effected|shall|upon")),
     tec(L("A pessoa sai quando quiser", "People leave when they want"), naoLe=L("segundos", "seconds")),
     tec(L("Há um caminho de volta", "There's a way back"), existe=alvo("link", "[[feira|market]]")),
     ve(L("Nada gira", "Nothing spins"), parado=".g")], L("", ""), SEM, comeca="visual"), 10,
    L("A tela final diz o que foi feito e o que fazer no sábado, e espera a pessoa. Melhor fim possível para um dia ruim.", "The final screen says what was done and what to do on Saturday, and waits for people. The best possible ending to a bad day."),
    L("A tela de fim ainda apressa, gira ou fala difícil. Quem anota o código devagar precisa de tempo, e de saber onde e quando usá-lo.", "The final screen still rushes, spins or talks stiffly. People who write the code down slowly need time, and to know where and when to use it.")),
  bancada(L("A ordem dos consertos", "The order of fixes"), "achados", orcamento(L("Sobraram seis pedidos e **8 dias** antes da próxima feira. O que entra?", "Six requests are left and **8 days** before the next market. What goes in?"), 8,
    [(L("Legenda revisada no vídeo que ensina a retirar a cesta", "Reviewed captions on the video showing how to collect the basket"), L("impede a retirada para quem não ouve", "blocks collection for people who don't hear"), 2, True, L("", "")),
     (L("Animação nova na página inicial", "A new animation on the home page"), L("enfeita", "decorates"), 3, False, L("", "")),
     (L("E-mail de confirmação em texto, no lugar da imagem", "Confirmation email as text, not an image"), L("impede saber o código sem ver a imagem", "blocks knowing the code without seeing the image"), 2, True, L("", "")),
     (L("Teste automático de teclado e axe nas três tarefas", "Automated keyboard and axe test on the three tasks"), L("impede que as barreiras voltem", "keeps barriers from coming back"), 4, True, L("", "")),
     (L("Trocar o cinza dos ícones por outro cinza", "Change the icons' grey for another grey"), L("gosto; já tem contraste de 5", "taste; contrast is already 5"), 1, False, L("", "")),
     (L("Página sobre o compromisso da feira com a inclusão", "A page about the market's commitment to inclusion"), L("informa pouco e não muda tarefa", "says little and changes no task"), 2, False, L("", ""))], L("", ""), SEM), 5,
    L("Dois bloqueios e a trava para eles não voltarem: 8 dias certos.", "Two blockers and the lock that keeps them from returning: 8 days exactly."),
    L("Comece pelo que impede alguém de terminar e pelo que evita que tudo volte. Enfeite, gosto e promessa esperam.", "Start with whatever stops someone from finishing and whatever keeps it all from coming back. Decoration, taste and promises can wait.")),
  decisao(L("O que dizer a quem vem", "What to tell people"), "relato", L("A feira abre amanhã. A equipe testou as três tarefas com teclado, zoom e NVDA. Ninguém com deficiência participou ainda. O que publicar na página de acessibilidade?", "The market opens tomorrow. The team tested the three tasks with keyboard, zoom and NVDA. No disabled people have taken part yet. What do you publish on the accessibility page?"),
    [op("“A Feira da Gruta segue a WCAG 2.2 AA e é acessível a todas as pessoas.”", "“The Cave Market follows WCAG 2.2 AA and is accessible to everyone.”", 0, "Ninguém conferiu todos os critérios, e “todas as pessoas” é promessa que nenhum teste sustenta.", "No one checked every criterion, and “everyone” is a promise no test can back."),
     op("O que foi testado e como, o que falhou, o caminho alternativo, o que falta testar e um contato", "What was tested and how, what failed, the alternative route, what's left to test and a contact", 15, "Quem chega sabe o que esperar, como contornar e com quem falar. E você sabe qual é o próximo convite a fazer.", "People know what to expect, how to get round it and who to talk to. And you know which invitation to send next."),
     op("Nada por enquanto, até o teste com pessoas com deficiência acontecer", "Nothing for now, until testing with disabled people takes place", 5, "A cautela é boa, mas hoje alguém precisa saber que o seletor de data não funciona e que existe a lista.", "Caution is good, but today someone needs to know the date picker doesn't work and that the list exists.")]),
 ],
 "pagina": {
  "campos": [
   {"id": "resultado", "rot": L("A primeira frase do relatório", "The report's first sentence"), "ops": [
     {"t": L("“Corrigimos 23 erros de acessibilidade.”", "“We fixed 23 accessibility errors.”"), "ok": False, "porque": L("Vinte e três é muito? Quem decide quer saber quem consegue comprar.", "Is twenty-three a lot? Decision-makers want to know who can buy.")},
     {"t": L("“As três tarefas terminam nas quatro passagens testadas.”", "“All three tasks can be finished in the four passages tested.”"), "ok": True, "linha": L("As três tarefas (achar a banca, reservar e pagar) terminam nas quatro passagens testadas: visual, teclado, leitura e ampliada.", "All three tasks (find the stall, reserve and pay) can be finished in the four passages tested: visual, keyboard, reading and zoomed in.")},
     {"t": L("“A Feira agora é 100% acessível.”", "“The Market is now 100% accessible.”"), "ok": False, "porque": L("Cem por cento de quê? Ainda não houve teste com pessoas com deficiência.", "A hundred per cent of what? There's been no testing with disabled people yet.")}]},
   {"id": "prova", "rot": L("A evidência que vai junto", "The evidence that goes with it"), "ops": [
     {"t": L("Cada barreira com lugar, ação, impacto e conserto, antes e depois", "Each barrier with place, action, impact and fix, before and after"), "ok": True, "linha": L("Cada barreira tem lugar, ação, impacto e conserto, com o antes e o depois, para qualquer pessoa repetir.", "Each barrier has a place, action, impact and fix, with before and after, so anyone can repeat it.")},
     {"t": L("A captura da nota 100 do Lighthouse", "A screenshot of Lighthouse's 100 score"), "ok": False, "porque": L("Lembra da minha página com nota 100? Não dava para comprar nada.", "Remember my page with a score of 100? You couldn't buy a thing.")},
     {"t": L("Um vídeo da equipe navegando de olhos vendados", "A video of the team browsing blindfolded"), "ok": False, "porque": L("Isso mostra a equipe perdida. Eu não navego perdida.", "That shows the team lost. I don't browse lost.")}]},
   {"id": "proximo", "rot": L("O próximo passo", "The next step"), "ops": [
     {"t": L("“Revisar de novo se alguém reclamar.”", "“Review again if someone complains.”"), "ok": False, "porque": L("Quem não consegue entrar quase nunca consegue reclamar.", "People who can't get in can rarely complain.")},
     {"t": L("“Manter tudo como está, porque já passou.”", "“Leave everything as it is, since it passed.”"), "ok": False, "porque": L("Na próxima mudança a barreira volta. Quem segura a porta?", "With the next change, the barrier returns. Who's holding the door?")},
     {"t": L("“Sessões pagas com pessoas com deficiência em 30 dias, e teste automático a cada mudança.”", "“Paid sessions with disabled people within 30 days, and an automated test on every change.”"), "ok": True, "linha": L("Em 30 dias, sessões pagas com pessoas com deficiência. A cada mudança, o teste automático refaz as três tarefas.", "Within 30 days, paid sessions with disabled people. On every change, the automated test repeats the three tasks.")}]}],
  "folha": L("Feira da Gruta: relatório de acessibilidade\nServiço fictício do jogo Bat.a11y\n\nResultado\n{resultado}\n\nEvidência\n{prova}\n\nO que ainda falha\nO seletor de data de outra empresa só funciona com o mouse. A lista de datas ao lado faz o mesmo, com o mesmo preço e prazo. O conserto foi cobrado, com data.\n\nO que não foi testado\nAinda não houve sessão com pessoas com deficiência. O teste de leitura foi feito pela equipe, com NVDA.\n\nPróximo passo\n{proximo}",
             "Cave Market: accessibility report\nA fictional service from the game Bat.a11y\n\nResult\n{resultado}\n\nEvidence\n{prova}\n\nWhat still fails\nAnother company's date picker only works with a mouse. The list of dates next to it does the same, at the same price and deadline. A dated fix has been requested.\n\nWhat wasn't tested\nThere have been no sessions with disabled people yet. The reading test was done by the team, with NVDA.\n\nNext step\n{proximo}"),
  "cena": [
   ("caio", L("Comprei uma cesta. Sem mouse, de primeira. Agora falta reclamarem do frete.", "I bought a basket. No mouse, first try. Now all that's left is complaining about the shipping.")),
   ("iris", L("Ouvi “Cesta reservada para sábado”. Quatro palavras. Era só isso que eu queria.", "I heard “Basket reserved for Saturday”. That's all I ever wanted.")),
   ("mel", L("Li a página inteira sem fechar nenhuma janela. Ainda sobrou atenção para o lanche.", "I read the whole page without closing a single pop-up. I even had attention left for a snack.")),
   ("lume", L("Medi as cores antes de me apaixonar. Ficou bonito, e no sol ainda dá para ler.", "I measured the colours before falling in love. It looks lovely, and you can still read it in the sun.")),
   ("bat", L("A porta está aberta. Ela fecha sozinha se ninguém olhar. Volte sempre, e traga gente para testar.", "The door is open. It closes by itself if no one's looking. Come back often, and bring people to test."))]},
}
for d in PROJETO["pagina"]["cena"]: assert d[0] in QUEM
PROJETO["pagina"]["cena"] = [list(x) for x in PROJETO["pagina"]["cena"]]
t = {}
for d in PROJETO["decisoes"]: t[d["dimensao"]] = t.get(d["dimensao"], 0) + (d.get("pontos") or max(o["pontos"] for o in d["opcoes"]))
assert t == {"tarefas": 35, "achados": 25, "consertos": 25, "relato": 15}, t
