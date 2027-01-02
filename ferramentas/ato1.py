"""Salão 1, Eco: Eco, Dobras e Tinta."""
from conteudo import *
M = []

# ================= 01 Eco =================
LOJA = """<h1>[[Seu carrinho|Your cart]]</h1>
<p>[[1 lanterna de papel|1 paper lantern]]: <strong>R$ 48,00</strong></p>
<div class="finalizar" onclick="finalizar()">[[Finalizar compra|Place order]]</div>
<p id="aviso" role="status"></p>"""
LOJA_CSS = """.finalizar {
  display: inline-block;
  padding: 12px 20px;
  border: 1px solid #ccc;
  background: #fff;
  color: #999;
  font: inherit;
  cursor: pointer;
}"""
LOJA_AC = {"finalizar": "avisar('aviso', '[[Compra feita. Número 27.|Order placed. Number 27.]]')"}

M.append(missao("m01a", L("O botão que não existia", "The button that didn't exist"), "caio",
    L("A loja da gruta tem um botão lindo de finalizar compra. Com o mouse, funciona. Eu uso o teclado, porque minhas patas tremem. Apertei Tab até cansar e nunca cheguei nele. A Íris, que ouve a página, nem ficou sabendo que era um botão.",
      "The cave shop has a lovely checkout button. With a mouse, it works. I use the keyboard, because my paws shake. I pressed Tab until I was worn out and never reached it. Íris, who listens to the page, never even learned it was a button."),
    L("**Acessibilidade digital** (a11y, para encurtar) é fazer uma página que as pessoas conseguem usar até o fim, cada uma do seu jeito. Aqui você percorre a mesma página em quatro **passagens**:\n- **Visual**: como aparece na tela.\n- **Teclado**: só com Tab, Enter e Espaço.\n- **Leitura**: o que um leitor de tela encontra.\n- **Ampliada**: com zoom de 400%.\nA pergunta é sempre a mesma: dá para terminar a tarefa?",
      "**Digital accessibility** (a11y for short) means building a page people can use all the way through, each in their own way. Here you walk the same page through four **passages**:\n- **Visual**: as it shows on screen.\n- **Keyboard**: only Tab, Enter and Space.\n- **Reading**: what a screen reader finds.\n- **Zoomed in**: at 400% zoom.\nThe question is always the same: can you finish the task?"),
    [termo(L("Barreira", "Barrier"), L("Algo na página que impede alguém de terminar a tarefa.", "Something on the page that stops someone from finishing the task.")),
     termo(L("Leitor de tela", "Screen reader"), L("Programa que transforma a página em fala ou em braille. Usado por pessoas cegas, com baixa visão ou com dificuldade de ler.", "Software that turns the page into speech or braille. Used by people who are blind, have low vision or find reading hard.")),
     termo(L("Foco", "Focus"), L("O lugar onde o teclado está agora. Tab leva o foco ao próximo controle.", "Where the keyboard is right now. Tab moves focus to the next control."))],
    [escolha(L("Percorra a página só com o **teclado**. O que acontece com a compra?", "Walk the page with the **keyboard** only. What happens to the order?"),
        [(L("O Tab passa direto: nada na página recebe foco", "Tab goes straight past: nothing on the page takes focus"), True, None),
         (L("O foco chega no botão, mas não aparece", "Focus reaches the button, but you can't see it"), False, L("Isso também acontece por aí, mas olhe a contagem de paradas: aqui são zero.", "That happens too, but look at the stop count: here it's zero.")),
         (L("O botão recebe foco, e só o Enter falha", "The button takes focus, and only Enter fails"), False, L("Para falhar no Enter, o foco teria de chegar lá. Ele não chega.", "For Enter to fail, focus would have to get there. It doesn't."))],
        L("O “botão” é uma `<div>` com clique. Para o navegador, é uma caixa com texto: não entra na fila do Tab, não responde ao Enter e, na leitura, aparece como texto solto.", "The “button” is a `<div>` with a click. To the browser it's a box with text: it doesn't join the Tab queue, doesn't answer Enter and, in reading, shows up as loose text."),
        [L("Escolha a passagem Teclado e aperte Tab algumas vezes.", "Pick the Keyboard passage and press Tab a few times."), L("A frase debaixo da página diz quantas paradas existem.", "The sentence under the page says how many stops there are.")],
        contexto=pagina(LOJA, LOJA_CSS, LOJA_AC, comeca="teclado")),
     corrigir(L("Faça a compra terminar nas **quatro** passagens, com a mudança mais simples", "Make the order work in **all four** passages, with the simplest change"),
        LOJA, LOJA_CSS,
        [troca(L("Dar foco à caixa com `tabindex=\"0\"`", "Give the box focus with `tabindex=\"0\"`"), ('<div class="finalizar"', '<div class="finalizar" tabindex="0"'), certa=False, porque=L("O Tab passa a parar ali, mas o Enter continua sem efeito, e a leitura ainda não diz que é um botão.", "Tab now stops there, but Enter still does nothing, and reading still doesn't say it's a button.")),
         troca(L("Trocar a `<div>` por um `<button>` de verdade", "Swap the `<div>` for a real `<button>`"), ('<div class="finalizar"', '<button class="finalizar"'), ("[[Finalizar compra|Place order]]</div>", "[[Finalizar compra|Place order]]</button>")),
         troca(L("Escrever “(botão)” depois do texto", "Write “(button)” after the text"), ("[[Finalizar compra|Place order]]</", "[[Finalizar compra (botão)|Place order (button)]]</"), certa=False, porque=L("A palavra avisa que é um botão, mas ele continua sem funcionar pelo teclado.", "The word says it's a button, but it still doesn't work from the keyboard.")),
         troca(L("Escurecer o texto de `#999` para `#595959`", "Darken the text from `#999` to `#595959`"), ("color: #999", "color: #595959", "css"))],
        [tec(L("A compra termina com Tab e Enter", "The order goes through with Tab and Enter"), tarefa=[["ate", alvo("button", "[[finalizar compra|place order]]")], ["Enter"]], entao=[{"fez": "finalizar"}]),
         tec(L("Dá para ver onde o foco está", "You can see where focus is"), focoVisivel=True),
         lei(L("É lido como botão, com nome", "It's read as a button, with a name"), existe=alvo("button", "^[[finalizar compra|place order]]$")),
         ve(L("“Finalizar compra” está escrito na tela", "“Place order” is written on the screen"), True, texto=B("[[finalizar compra|place order]]")),
         ve(L("O texto do botão tem contraste de 4,5", "The button text has 4.5 contrast"), contraste=alvo("button"), min=4.5),
         amp(L("Tudo cabe com 400% de zoom", "Everything fits at 400% zoom"), True, refluxo=True)],
        L("Um `<button>` já recebe foco, responde ao Enter e ao Espaço e se apresenta como botão. Com a `<div>` seria preciso `tabindex`, `role` e um tratamento de teclas: três remendos para chegar ao que o elemento certo dá de graça. O cinza `#999` no branco tem contraste de 2,84 para 1; o mínimo para texto comum é 4,5.",
          "A `<button>` already takes focus, answers Enter and Space and introduces itself as a button. With the `<div>` you'd need `tabindex`, `role` and key handling: three patches to reach what the right element gives for free. Grey `#999` on white has a contrast of 2.84 to 1; the minimum for regular text is 4.5."),
        [L("Que elemento do HTML já nasce como botão?", "Which HTML element is born a button?"), L("São duas barreiras: uma no elemento, outra na cor do texto.", "There are two barriers: one in the element, one in the text colour.")],
        acoes=LOJA_AC, comeca="teclado")],
    escolha(L("Agora o botão está certo, mas o cartão foi recusado. A única pista é a **borda vermelha** no campo. O que resolve para todo mundo?", "Now the button is right, but the card was declined. The only clue is a **red border** on the field. What fixes it for everyone?"),
        [(L("Trocar o campo por outro elemento, como fizemos com o botão", "Swap the field for another element, as we did with the button"), False, L("O campo já é um `<input>` com rótulo. O que falta é informação.", "The field is already a labelled `<input>`. What's missing is information.")),
         (L("Escrever o erro em texto e ligar esse texto ao campo", "Write the error as text and tie that text to the field"), True, None),
         (L("Deixar a borda mais grossa e de um vermelho mais forte", "Make the border thicker and a stronger red"), False, L("Quem ouve a página continua sem saber, e quem vê só sabe que algo está errado, não o quê.", "Someone listening still doesn't know, and someone looking knows something is wrong, but not what."))],
        L("A cor pode ajudar, mas não pode ser o único sinal. “Número do cartão incompleto: faltam 2 dígitos”, ligado ao campo, serve para quem vê, para quem ouve e para quem está cansado.", "Colour can help, but it can't be the only signal. “Card number incomplete: 2 digits missing”, tied to the field, works for people who see, people who listen and people who are tired."),
        [L("Percorra na Leitura: o que se ouve ao chegar no campo?", "Walk it in Reading: what do you hear on reaching the field?"), L("A barreira agora não é o elemento. É o que ninguém disse.", "This time the barrier isn't the element. It's what nobody said.")],
        contexto=pagina("""<h1>[[Pagamento|Payment]]</h1>
<label for="cartao">[[Número do cartão|Card number]]</label><br>
<input id="cartao" class="erro" value="4929 1032 1138 12">
<button>[[Pagar|Pay]]</button>""", ".erro { border: 2px solid #c62828; }", comeca="leitura", palavras=L("Um campo “Número do cartão” com a borda vermelha e um botão Pagar. Nenhuma frase explica o vermelho.", "A “Card number” field with a red border and a Pay button. No sentence explains the red."))),
    L("Procure a barreira na página, nunca na pessoa. E comece pelo elemento nativo: ele já traz foco, teclado e nome.", "Look for the barrier in the page, never in the person. And start with the native element: it already brings focus, keyboard and a name."),
    [escolha(L("Por que o `<button>` é melhor do que uma `<div>` com clique?", "Why is a `<button>` better than a `<div>` with a click?"),
        [(L("Porque carrega mais rápido", "Because it loads faster"), False, L("A diferença de tempo é nenhuma. Pense no Tab.", "There's no difference in time. Think of Tab.")),
         (L("Porque já recebe foco, teclas e papel", "Because it already has focus, keys and a role"), True, None),
         (L("Porque a `<div>` não aceita CSS", "Because a `<div>` can't be styled"), False, L("As duas aceitam o mesmo CSS.", "Both take the same CSS."))],
        L("O elemento nativo já vem com comportamento de teclado e com o papel que os leitores de tela anunciam.", "The native element comes with keyboard behaviour and with the role screen readers announce."),
        [L("O que a `<div>` não fazia quando o Caio apertou Tab?", "What didn't the `<div>` do when Caio pressed Tab?"), L("São três coisas de uma vez.", "It's three things at once.")])]))

M.append(missao("m01b", L("Cinco pessoas, a mesma compra", "Five people, the same order"), "mel",
    L("Cinco moradores tentaram comprar a mesma lanterna. Cinco desistiram. O relatório da loja culpou cada um deles: “a cliente não enxerga”, “o cliente treme”. Joguei fora. Vamos escrever outro.",
      "Five residents tried to buy the same lantern. Five gave up. The shop's report blamed each of them: “the customer can't see”, “the customer shakes”. I threw it away. Let's write another one."),
    L("Uma barreira pega gente muito diferente pelo mesmo motivo. Quem usa uma mão só pode ter uma deficiência **permanente**, estar com o braço quebrado (**temporária**) ou segurando um bebê (**da situação**).\n- O conserto serve para os três.\n- Isso não apaga a diferença: o braço sara, e a situação passa. Para quem tem a deficiência, a barreira volta todo dia.\n- Por isso o relatório fala da **página**: o que ela exige, e de quem.",
      "One barrier catches very different people for the same reason. Someone using one hand may have a **permanent** disability, a broken arm (**temporary**) or a baby in their lap (**situational**).\n- The fix works for all three.\n- That doesn't erase the difference: the arm heals, and the situation passes. For a disabled person, the barrier is back every day.\n- That's why the report talks about the **page**: what it demands, and from whom."),
    [T("Modelo social", "Social model", "Ideia de que a deficiência aparece no encontro entre a pessoa e as barreiras em volta dela. Está no artigo 2º da Lei Brasileira de Inclusão.", "The idea that disability shows up where a person meets the barriers around them. Brazil's Inclusion Law uses it in article 2."),
     T("Tarefa essencial", "Essential task", "Aquilo que a pessoa veio fazer. Se ela não termina, o resto da página não importa.", "What the person came to do. If they can't finish it, the rest of the page doesn't matter.")],
    [classificar(L("A barreira é a mesma: um botão pequeno demais para tocar. Em cada caso, a condição é permanente, temporária ou da situação?", "The barrier is the same: a button too small to tap. In each case, is the condition permanent, temporary or situational?"),
        [("p", L("Permanente", "Permanent")), ("t", L("Temporária", "Temporary")), ("s", L("Da situação", "Situational"))],
        [(L("Caio, que tem tremor nas patas", "Caio, whose paws shake"), "p"), (L("Um entregador de luvas, na chuva", "A courier wearing gloves in the rain"), "s"),
         (L("Uma esquila com o pulso enfaixado por um mês", "A squirrel with a bandaged wrist for a month"), "t"), (L("Um tatu que nasceu sem uma das patas", "An armadillo born without one paw"), "p"),
         (L("Um pai que segura o filhote no colo", "A father holding his cub"), "s")],
        L("Aumentar o botão resolve os cinco casos. Mas só dois deles vão encontrar botões assim pelo resto da vida, e é por eles que a tarefa não pode esperar.", "A bigger button fixes all five cases. But two of them will meet buttons like this for life, and for them the work can't wait."),
        dicas("Pergunte: isso passa? Quando?", "Ask: does this pass? When?", "Situação muda em minutos; temporária, em semanas.", "A situation changes in minutes; temporary, in weeks.")),
     campos(L("Reescreva o relatório: em cada linha, escolha a frase que põe a **barreira na página**", "Rewrite the report: on each line, pick the sentence that puts the **barrier in the page**"),
        [item(L("“A Íris é cega e não consegue comprar.”", "“Íris is blind and can't buy.”"),
            [o("O botão de comprar não tem nome para o leitor de tela", "The buy button has no name for the screen reader"),
             o("A Íris precisa da ajuda de alguém que enxergue para comprar", "Íris needs the help of someone who can see to buy things", "A falta continua nela. O que a página deixou de dizer?", "The lack is still hers. What did the page fail to say?"),
             o("Pessoas cegas têm dificuldade com lojas virtuais", "Blind people struggle with online shops", "A Íris compra em outras lojas. Qual é o problema desta?", "Íris buys from other shops. What's wrong with this one?")]),
         item(L("“O Caio é lento e perde o carrinho.”", "“Caio is slow and loses his cart.”"),
            [o("O Caio deveria escolher os produtos antes de entrar na loja", "Caio should choose what he wants before he enters the shop", "É pedir que ele se adapte a um relógio que alguém inventou.", "That asks him to adapt to a clock someone made up."),
             o("O carrinho expira em 3 minutos, sem aviso", "The cart expires after 3 minutes, with no warning"),
             o("Pessoas com tremor demoram mais que a média para comprar", "People with tremors take longer than average to buy", "Pode ser, mas quem decidiu que 3 minutos bastam foi a loja.", "Maybe, but the shop decided 3 minutes was enough.")]),
         item(L("“A Mel se distrai e esquece a senha.”", "“Mel gets distracted and forgets her password.”"),
            [o("A Mel não presta atenção ao que a loja pede na hora de entrar", "Mel doesn't pay attention to what the shop asks at login", "Atenção não é o defeito. Releia o que a loja pede.", "Attention isn't the defect. Reread what the shop asks for."),
             o("Falta à Mel um método para guardar as senhas", "Mel needs a method for keeping her passwords", "Ela tem: um gerenciador de senhas. A loja deixa usar?", "She has one: a password manager. Does the shop let her use it?"),
             o("O login impede colar a senha guardada", "The login blocks pasting a saved password")])],
        L("Frase sobre a pessoa não tem conserto. Frase sobre a página vira tarefa: dar nome ao botão, tirar o limite, deixar colar a senha.", "A sentence about the person can't be fixed. A sentence about the page becomes a task: name the button, drop the limit, allow pasting."),
        dicas("Procure a frase em que dá para trocar o verbo por “consertar”.", "Look for the sentence you could follow with “so let's fix it”.", "Se a frase descreve alguém, e não a página, passe adiante.", "If the sentence describes someone instead of the page, move on."))],
    escolha(L("Três avisos chegaram sobre a página de matrícula. Qual deles a equipe consegue consertar **sem perguntar mais nada**?", "Three messages came in about the enrolment page. Which one can the team fix **without asking anything else**?"),
        [o("“O site não é acessível. Uma vergonha. Alguém precisa tomar providências.”", "“The website isn't accessible. Shameful. Someone has to do something.”", "A raiva é justa, mas não diz onde nem o que aconteceu.", "The anger is fair, but it doesn't say where or what happened."),
         o("“No passo 2 da matrícula, o Tab pula o botão ‘Anexar documento’ e vai direto ao rodapé.”", "“In step 2 of the enrolment, Tab skips the ‘Attach document’ button and goes to the footer.”"),
         o("“Pessoas com deficiência motora não conseguem fazer a matrícula por aqui.”", "“People with motor disabilities can't enrol through this page.”", "Quem é afetado está dito. Falta o que a página faz, e em que ponto.", "It says who is affected. It doesn't say what the page does, or where.")],
        L("Lugar, ação e resultado. Com os três, qualquer pessoa da equipe repete o problema e sabe quando ele foi embora.", "Place, action and result. With all three, anyone on the team can repeat the problem and knows when it's gone."),
        dicas("Com qual deles você abriria a página e veria o problema?", "With which one could you open the page and see the problem?", "Procure lugar, ação e resultado.", "Look for place, action and result.")),
    L("Um bom relato diz o lugar, a ação e o que a página fez. A pessoa aparece como quem foi impedida, nunca como o defeito.", "A good report says the place, the action and what the page did. People appear as the ones who were blocked, never as the defect."),
    [escolha(L("Um botão maior ajuda o Caio, quem quebrou o braço e quem está com um bebê no colo. O que isso **não** quer dizer?", "A bigger button helps Caio, someone with a broken arm and someone holding a baby. What does this **not** mean?"),
        [o("Que o mesmo conserto pode servir a mais de um grupo de pessoas", "That one fix can work for more than one group of people", "Isso é verdade: o botão serviu aos três.", "That's true: the button worked for all three."),
         o("Que a situação dos três é igual e dura o mesmo tempo", "That all three are in the same situation for the same length of time"),
         o("Que a barreira estava no botão, e não nas pessoas que tentaram tocar nele", "That the barrier was in the button, not in the people trying to tap it", "Isso também é verdade.", "That's true as well.")],
        L("Para duas delas a barreira passa em semanas ou minutos. Para o Caio, ela está em toda página que ninguém consertou.", "For two of them the barrier passes in weeks or minutes. For Caio, it's on every page nobody fixed."),
        dicas("Duas frases são verdadeiras.", "Two of the sentences are true.", "Quem encontra essa barreira amanhã de novo?", "Who meets this barrier again tomorrow?"))]))

M.append(missao("m01c", L("Com o que cada um navega", "What each one navigates with"), "iris",
    L("Me perguntam se eu “consigo” usar computador. Programo há doze anos. Uso leitor de tela numa velocidade que você não acompanharia. O que me para não é a tela: é botão sem nome. Hoje você vai ver o que cada ferramenta pede à página.",
      "People ask if I “can” use a computer. I've been programming for twelve years. I run my screen reader at a speed you couldn't follow. What stops me isn't the screen: it's buttons with no name. Today you'll see what each tool asks of the page."),
    L("**Tecnologia assistiva** é a ferramenta que a pessoa usa para chegar até a página. Nenhuma delas adivinha: todas leem o que o HTML diz.\n- **Leitor de tela** (NVDA, JAWS, VoiceOver, TalkBack): precisa de nome, papel e estado.\n- **Controle por voz** (Voice Control, Dragon): a pessoa diz “clicar em Enviar”. O nome precisa conter o texto que se vê.\n- **Acionador**: um ou dois botões físicos, que vão de parada em parada. Precisa de uma ordem curta e lógica.\n- **Ampliador**: mostra um pedaço da tela por vez. Precisa que o aviso apareça perto da ação.\nCada pessoa usa do seu jeito. Ver um exemplo não substitui perguntar a quem usa.",
      "**Assistive technology** is the tool someone uses to get to the page. None of them guess: they all read what the HTML says.\n- **Screen readers** (NVDA, JAWS, VoiceOver, TalkBack): need name, role and state.\n- **Voice control** (Voice Control, Dragon): the person says “click Submit”. The name has to contain the text you see.\n- **Switch**: one or two physical buttons that move from stop to stop. Needs a short, logical order.\n- **Magnifier**: shows one piece of the screen at a time. Needs messages to show up near the action.\nEach person has their own way. Seeing an example doesn't replace asking someone who uses it."),
    [T("Nome acessível", "Accessible name", "O texto pelo qual um controle é chamado: o que o leitor de tela fala e o que a pessoa diz no controle por voz.", "The text a control goes by: what the screen reader says, and what people say with voice control."),
     T("Papel", "Role", "O que a coisa é: botão, link, campo, título.", "What the thing is: button, link, field, heading."),
     T("Estado", "State", "Como ela está agora: marcada, recolhida, obrigatória.", "How it is right now: checked, collapsed, required.")],
    [classificar(L("A página falhou de quatro jeitos. Quem para **primeiro** em cada um?", "The page failed in four ways. Who gets stopped **first** by each one?"),
        [("l", L("Quem usa leitor de tela", "Screen reader users")), ("v", L("Quem usa a voz", "Voice control users")), ("a", L("Quem usa acionador", "Switch users")), ("z", L("Quem usa ampliador", "Magnifier users"))],
        [(L("O botão mostra “Enviar”, mas o nome no código é “confirmar-form”", "The button shows “Submit”, but its name in the code is “confirmar-form”"), "v"),
         (L("O gráfico é uma imagem sem texto alternativo", "The chart is an image with no alternative text"), "l"),
         (L("O erro aparece no canto oposto ao do botão que foi apertado", "The error shows up in the corner opposite the button that was pressed"), "z"),
         (L("Há 60 links no menu antes do primeiro campo, e nenhum atalho", "There are 60 links in the menu before the first field, and no shortcut"), "a")],
        L("“Primeiro” não é “só”. Os 60 links também cansam quem usa teclado e leitor de tela, e o nome trocado confunde quem ouve. Uma falha quase nunca pega um grupo só.", "“First” isn't “only”. Sixty links also wear out keyboard and screen reader users, and the swapped name confuses listeners. A failure almost never catches a single group."),
        dicas("O que cada pessoa diz, ouve, aperta ou vê naquele momento?", "What does each person say, hear, press or see at that moment?", "Quem usa a voz lê o botão em voz alta. Quem usa ampliador vê um pedaço só.", "Voice users read the button out loud. Magnifier users see one piece only.")),
     corrigir(L("O Caio diz “clicar em Enviar” e nada acontece. Faça o controle por voz e o leitor de tela chamarem o botão **pelo que está escrito nele**", "Caio says “click Submit” and nothing happens. Make voice control and the screen reader call the button **by what's written on it**"),
        """<h1>[[Fale com a gruta|Contact the cave]]</h1>
<label for="msg">[[Mensagem|Message]]</label><br>
<textarea id="msg" rows="3"></textarea><br>
<button aria-label="confirmar-form" onclick="enviar()">[[Enviar|Submit]]</button>
<p id="aviso" role="status"></p>""", """button {
  padding: 10px 24px;
  background: #22324f;
  color: #fff;
  border: 0;
}""",
        [troca(L("Trocar o `aria-label` por “Botão que manda a mensagem”", "Change the `aria-label` to “Button that sends the message”"), ('aria-label="confirmar-form"', 'aria-label="[[Botão que manda a mensagem|Button that sends the message]]"'), certa=False, porque=L("Ficou mais claro para quem ouve, mas a palavra escrita no botão ainda não está no nome. O comando de voz continua falhando.", "Clearer for listeners, but the word on the button still isn't in the name. The voice command still fails.")),
         troca(L("Tirar o `aria-label`", "Remove the `aria-label`"), (' aria-label="confirmar-form"', "")),
         troca(L("Escrever “confirmar-form” no botão, para os dois ficarem iguais", "Write “confirmar-form” on the button, so both match"), (">[[Enviar|Submit]]<", ">confirmar-form<"), certa=False, porque=L("Agora combinam, mas ninguém sabe o que é “confirmar-form”.", "They match now, but nobody knows what “confirmar-form” is."))],
        [lei(L("O nome do botão é o texto que se vê", "The button's name is the text you see"), existe=alvo("button", "[[enviar|submit]]", rot=L("Enviar", "Submit"))),
         tec(L("O envio funciona e o aviso é anunciado", "Submitting works and the message is announced"), tarefa=[["ate", alvo("button")], ["marco"], ["Enter"]], entao=[{"ouve": B("[[mensagem enviada|message sent]]")}]),
         ve(L("O botão continua dizendo “Enviar”", "The button still says “Submit”"), True, texto=["button", B("[[Enviar|Submit]]")])],
        L("O texto do próprio botão já é o nome. O `aria-label` toma o lugar dele, e ninguém mais na tela percebe. A WCAG trata disso no critério 2.5.3, Rótulo no nome. O conserto mais simples aqui foi apagar.", "The button's own text is already its name. `aria-label` takes its place, and nobody looking at the screen notices. WCAG covers this in 2.5.3, Label in Name. The simplest fix here was deleting."),
        dicas("Na Leitura, compare o que se ouve com o que está escrito.", "In Reading, compare what you hear with what's written.", "De onde vem o nome quando existe `aria-label`?", "Where does the name come from when there's an `aria-label`?"),
        acoes={"enviar": "avisar('aviso', '[[Mensagem enviada.|Message sent.]]')"}, comeca="leitura", sem_css=True)],
    escolha(L("A equipe quer saber se o novo menu funciona para quem usa leitor de tela. O que vale mais como próximo passo?", "The team wants to know if the new menu works for screen reader users. What's the most useful next step?"),
        [o("Pedir a alguém da equipe que feche os olhos e tente usar o site por uma hora", "Ask someone on the team to close their eyes and try to use the site for an hour", "Isso mostra como é começar sem treino. Não mostra como navega quem usa todo dia.", "That shows what it's like to start untrained. It doesn't show how daily users move around."),
         o("Convidar quem usa leitor de tela todo dia e ver se termina a tarefa", "Invite people who use a screen reader daily and see whether they finish the task"),
         o("Ler a documentação do leitor de tela e deduzir o que ele vai anunciar em cada item", "Read the screen reader's documentation and work out what it will announce for each item", "Ajuda a entender, mas não diz se alguém termina a tarefa.", "It helps you understand, but it doesn't tell you whether anyone finishes the task.")],
        L("Simular a deficiência costuma ensinar medo. Quem navega assim todo dia tem atalhos, estratégias e opiniões. E o tempo dessa pessoa é trabalho: combine e pague.", "Simulating disability tends to teach fear. People who navigate this way daily have shortcuts, strategies and opinions. And their time is work: agree on it and pay for it."),
        dicas("Quem sabe a resposta?", "Who knows the answer?", "Um dia de venda nos olhos não vira doze anos de prática.", "One day with a blindfold doesn't become twelve years of practice.")),
    L("Nome, papel e estado: é o que toda tecnologia assistiva pede. E o nome começa pelo texto que já está na tela.", "Name, role and state: that's what every assistive technology asks for. And the name starts with the text already on screen."),
    [escolha(L("Um botão mostra “Buscar” e tem `aria-label=\"lupa\"`. Quem é barrado?", "A button shows “Search” and has `aria-label=\"magnifier\"`. Who gets blocked?"),
        [o("Ninguém: o texto visível sempre vale mais que o `aria-label`", "No one: visible text always beats `aria-label`", "É o contrário: o `aria-label` toma o lugar do texto.", "It's the other way round: `aria-label` takes the text's place."),
         o("Quem só usa o mouse, porque o clique deixa de funcionar", "Mouse-only users, because the click stops working", "O clique não muda. O que muda é o nome.", "The click doesn't change. The name does."),
         o("Quem usa comando de voz e diz “clicar em Buscar”", "Voice control users who say “click Search”")],
        L("O controle por voz procura um controle chamado “Buscar” e só encontra “lupa”.", "Voice control looks for something called “Search” and only finds “magnifier”."),
        dicas("Como a voz encontra o botão?", "How does voice find the button?", "Pelo nome acessível.", "By its accessible name."))]))

# ================= 02 Dobras =================
JORNAL = """<div class="grande">[[Jornal da gruta|Cave news]]</div>
<div class="medio">[[Avisos|Notices]]</div>
<p>[[A ponte fecha na terça.|The bridge closes on Tuesday.]]</p>
<div class="medio">[[Agenda|Calendar]]</div>
<p>[[Feira de frutas no sábado.|Fruit market on Saturday.]]</p>
<div class="medio">[[Classificados|Classifieds]]</div>
<p>[[Troco sementes por lanterna.|Will trade seeds for a lantern.]]</p>"""
M.append(missao("m02a", L("Parece título, mas é caixa", "Looks like a heading, but it's a box"), "iris",
    L("Abri o jornal da gruta e pedi a lista de títulos, como faço em toda página. Resposta: nenhum título. Tive de ouvir tudo, do começo, para saber se a ponte abre na terça. Na tela, me dizem que os títulos são enormes.",
      "I opened the cave news and asked for the list of headings, as I do on every page. Answer: no headings. I had to listen to all of it, from the top, to find out if the bridge is open on Tuesday. On screen, I'm told, the headings are huge."),
    L("**HTML semântico** é usar cada etiqueta pelo que ela significa. O CSS muda a aparência; quem diz “isto é um título” é o `<h1>`, o `<h2>`.\n- O nível conta a **hierarquia**. Tamanho é com o CSS: `<h2>` é um assunto dentro do `<h1>`.\n- Os níveis descem um por vez. Depois de um `<h2>` vem outro `<h2>` ou um `<h3>`.\n- Na pesquisa da WebAIM de 2026 com quem usa leitor de tela, 67,8% disseram que começam pelos títulos quando procuram algo numa página longa.",
      "**Semantic HTML** means using each tag for what it means. CSS changes the look; what says “this is a heading” is `<h1>`, `<h2>`.\n- The level tells the **hierarchy**, not the size: an `<h2>` is a subject inside the `<h1>`.\n- Levels go down one at a time. After an `<h2>` comes another `<h2>` or an `<h3>`.\n- In WebAIM's 2026 survey of screen reader users, 67.8% said they start with headings when looking for something on a long page."),
    [T("Título (heading)", "Heading", "Etiqueta de `<h1>` a `<h6>`. Leitores de tela saltam de um para o outro com uma tecla.", "A tag from `<h1>` to `<h6>`. Screen readers jump from one to the next with a single key."),
     T("Semântica", "Semantics", "O significado da etiqueta, separado da aparência.", "What a tag means, apart from how it looks.")],
    [escolha(L("Na passagem **Leitura**, peça “Só títulos”. O que aparece, e por quê?", "In the **Reading** passage, ask for “Headings only”. What shows up, and why?"),
        [o("Os quatro, porque a letra deles é maior que a dos parágrafos", "All four, because their text is bigger than the paragraphs", "Tamanho de letra é CSS. A leitura não vê.", "Text size is CSS. Reading doesn't see it."),
         o("Nenhum: no código, todos são `<div>`", "None: in the code, they're all `<div>`"),
         o("Só o primeiro, que está no alto da página e é o maior de todos", "Only the first, which is at the top of the page and the biggest of all", "Posição também não conta. Olhe as etiquetas.", "Position doesn't count either. Look at the tags.")],
        L("A `<div>` não significa nada. Com CSS ela fica idêntica a um título para quem vê, e continua sendo uma caixa qualquer para quem ouve.", "`<div>` means nothing. With CSS it looks just like a heading to people who see, and it's still any old box to people who listen."),
        dicas("Use o botão “Só títulos”.", "Use the “Headings only” button.", "A aparência vem do CSS; a estrutura vem de onde?", "The look comes from CSS; where does structure come from?"),
        contexto=pagina(JORNAL, ".grande { font-size: 30px; font-weight: 700; }\n.medio { font-size: 21px; font-weight: 700; margin-top: 16px; }", comeca="leitura")),
     corrigir(L("Dê títulos de verdade ao jornal: um assunto principal e três seções", "Give the news real headings: one main subject and three sections"),
        JORNAL, ".grande { font-size: 30px; font-weight: 700; }\n.medio { font-size: 21px; font-weight: 700; margin-top: 16px; }",
        [troca(L("“Jornal da gruta” vira `<h1>`", "“Cave news” becomes `<h1>`"), ('<div class="grande">[[Jornal da gruta|Cave news]]</div>', '<h1 class="grande">[[Jornal da gruta|Cave news]]</h1>')),
         troca(L("Avisos, Agenda e Classificados viram `<h4>`, que tem o tamanho de letra mais próximo", "Notices, Calendar and Classifieds become `<h4>`, whose default text size is closest"), *[(f'<div class="medio">{x}</div>', f'<h4 class="medio">{x}</h4>') for x in ("[[Avisos|Notices]]", "[[Agenda|Calendar]]", "[[Classificados|Classifieds]]")], certa=False, porque=L("O nível foi escolhido pelo tamanho. De 1 para 4, quem ouve acha que perdeu duas seções pelo caminho.", "The level was picked by size. Going from 1 to 4, listeners think they missed two sections along the way.")),
         troca(L("Avisos, Agenda e Classificados viram `<h2>`", "Notices, Calendar and Classifieds become `<h2>`"), *[(f'<div class="medio">{x}</div>', f'<h2 class="medio">{x}</h2>') for x in ("[[Avisos|Notices]]", "[[Agenda|Calendar]]", "[[Classificados|Classifieds]]")]),
         troca(L("Os parágrafos também viram `<h3>`, para nada ficar de fora", "The paragraphs become `<h3>` too, so nothing is left out"), ("<p>", "<h3>"), ("</p>", "</h3>"), certa=False, porque=L("Se tudo é título, a lista de títulos volta a ser a página inteira.", "If everything is a heading, the list of headings is the whole page again."))],
        [lei(L("Um título principal e três seções: 1, 2, 2, 2", "One main heading and three sections: 1, 2, 2, 2"), titulos=[1, 2, 2, 2]),
         lei(L("Os avisos continuam sendo parágrafos", "The notices are still paragraphs"), True, existe="p", n=3),
         ve(L("“Jornal da gruta” continua legível", "“Cave news” is still legible"), True, contraste="h1, h2, .grande, .medio")],
        L("As classes ficaram: o desenho não mudou. Quem ouve agora salta direto para “Agenda”. Em fevereiro de 2026, a WebAIM achou níveis pulados em 41,8% das páginas iniciais mais visitadas do mundo.", "The classes stayed, so the design didn't change. Listeners can now jump straight to “Calendar”. In February 2026, WebAIM found skipped levels on 41.8% of the world's most visited home pages."),
        dicas("Escolha o nível pela hierarquia e deixe o tamanho para o CSS.", "Choose the level by hierarchy and leave size to the CSS.", "Avisos, Agenda e Classificados são irmãos: todos dentro do jornal.", "Notices, Calendar and Classifieds are siblings: all inside the news."), comeca="leitura", sem_css=True)],
    escolha(L("Dentro de “Agenda” entrou “Ingressos para a feira”. O Lume achou o `<h3>` pequeno demais. O que fazer?", "“Market tickets” was added inside “Calendar”. Lume finds the `<h3>` too small. What should you do?"),
        [o("Usar `<h1>`, que já vem grande, e voltar ao `<h2>` depois dele", "Use `<h1>`, which already comes big, and go back to `<h2>` after it", "Para quem ouve, começou outra página.", "To listeners, another page just started."),
         o("Manter o `<h3>`, que diz o lugar dele, e aumentar a letra no CSS", "Keep the `<h3>`, which tells its place, and resize it in the CSS"),
         o("Trocar por um parágrafo em negrito, do tamanho que ele quiser", "Swap it for a bold paragraph, at whatever size he likes", "Resolve o desenho e tira o assunto da lista de títulos.", "It solves the design and takes the subject off the headings list.")],
        L("O nível responde “dentro de quê?”. O CSS responde “de que tamanho?”. As duas decisões não precisam brigar.", "The level answers “inside what?”. CSS answers “how big?”. The two decisions don't have to fight."),
        dicas("São duas perguntas: onde fica e que cara tem.", "There are two questions: where it belongs and how it looks.", "“Ingressos” está dentro de “Agenda”.", "“Tickets” is inside “Calendar”.")),
    L("O nível do título vem da hierarquia. O tamanho vem do CSS.", "Heading level comes from hierarchy. Size comes from CSS."),
    [escolha(L("Qual sequência de títulos está certa?", "Which sequence of headings is right?"),
        [o("h1, h2, h3, h2", "h1, h2, h3, h2"), o("h1, h3, h3, h2, h4", "h1, h3, h3, h2, h4", "De 1 para 3 falta um nível.", "From 1 to 3 a level is missing."), o("h2, h1, h2, h3, h1", "h2, h1, h2, h3, h1", "Há dois títulos principais, e o primeiro chega depois de um h2.", "There are two main headings, and the first one comes after an h2.")],
        L("Para baixo, um nível por vez. Para cima, pode voltar quantos precisar. A WCAG não reprova uma página só por pular um nível, mas quem ouve perde o fio.", "Going down, one level at a time. Going up, as many as you need. WCAG doesn't fail a page just for skipping a level, but listeners lose the thread."),
        dicas("Desça um degrau por vez.", "Go down one step at a time.", "Subir vários de uma vez pode.", "Going up several at once is fine."))]))

PORTAL = """<div class="topo">[[Prefeitura da Gruta|Cave Town Hall]]</div>
<div class="menu">
  <a href="#">[[Serviços|Services]]</a>
  <a href="#">[[Obras|Works]]</a>
  <a href="#">[[Contato|Contact]]</a>
</div>
<div class="corpo" id="conteudo">
  <h1>[[Segunda via da conta|Bill reprint]]</h1>
  <p>[[Tenha em mãos:|Have these ready:]]<br>- [[número da conta|account number]]<br>- [[documento|ID]]</p>
  <button>[[Emitir|Print]]</button>
</div>"""
M.append(missao("m02b", L("As portas da página", "The doors of the page"), "iris",
    L("Toda página da prefeitura começa com o mesmo menu. Na primeira, tudo bem. Na décima, já sei de cor “Serviços, Obras, Contato”. Eu queria uma tecla que me levasse ao conteúdo. Ela existe. A página é que não diz onde o conteúdo começa.",
      "Every town hall page starts with the same menu. On the first one, fine. By the tenth, I know “Services, Works, Contact” by heart. I'd like a key that takes me to the content. It exists. It's the page that doesn't say where the content starts."),
    L("As **regiões** são as portas da página. O HTML tem uma etiqueta para cada uma:\n- `<header>`: o topo do site.\n- `<nav>`: menus.\n- `<main>`: o conteúdo principal, um por página.\n- `<footer>`: o rodapé.\nE há estruturas menores: uma **lista** de verdade (`<ul>`, `<li>`) avisa quantos itens vêm. Um traço digitado antes da linha não avisa nada.\nRegião demais também atrapalha: se tudo é porta, ninguém sabe qual abrir.",
      "**Landmarks** are the doors of the page. HTML has a tag for each one:\n- `<header>`: the top of the site.\n- `<nav>`: menus.\n- `<main>`: the main content, one per page.\n- `<footer>`: the footer.\nThere are smaller structures too: a real **list** (`<ul>`, `<li>`) tells you how many items are coming. A dash typed at the start of a line tells you nothing.\nToo many landmarks get in the way as well: if everything is a door, no one knows which to open."),
    [T("Região (landmark)", "Landmark", "Parte da página com nome próprio, para onde o leitor de tela salta direto.", "A named part of the page that screen readers can jump straight to."),
     T("Link de pular", "Skip link", "Primeiro link da página, que leva ao conteúdo. Serve a quem usa teclado e enxerga, e por isso aparece ao receber foco.", "The first link on the page, leading to the content. It serves sighted keyboard users, so it appears when focused.")],
    [corrigir(L("Marque o topo, o menu e o conteúdo, e transforme os traços numa lista de verdade", "Mark the top, the menu and the content, and turn the dashes into a real list"),
        PORTAL, """.topo { background: #22324f; color: #fff; padding: 10px; }
.menu { background: #e2e6ee; padding: 10px; }
.menu a { margin-right: 14px; }""",
        [troca(L("Topo em `<header>`, menu em `<nav>`, conteúdo em `<main>`", "Top in `<header>`, menu in `<nav>`, content in `<main>`"), ('<div class="topo">[[Prefeitura da Gruta|Cave Town Hall]]</div>', '<header class="topo">[[Prefeitura da Gruta|Cave Town Hall]]</header>'), ('<div class="menu">', '<nav class="menu">'), ('</a>\n</div>', '</a>\n</nav>'), ('<div class="corpo" id="conteudo">', '<main class="corpo" id="conteudo">'), ('</button>\n</div>', '</button>\n</main>')),
         troca(L("Os dois itens em `<ul>` e `<li>`", "Both items in `<ul>` and `<li>`"), ("[[Tenha em mãos:|Have these ready:]]<br>- [[número da conta|account number]]<br>- [[documento|ID]]</p>", "[[Tenha em mãos:|Have these ready:]]</p>\n  <ul>\n    <li>[[número da conta|account number]]</li>\n    <li>[[documento|ID]]</li>\n  </ul>")),
         troca(L("Topo, menu e conteúdo em três `<section>`", "Top, menu and content in three `<section>`"), ('<div class="topo">[[Prefeitura da Gruta|Cave Town Hall]]</div>', '<section class="topo">[[Prefeitura da Gruta|Cave Town Hall]]</section>'), ('<div class="menu">', '<section class="menu">'), ('</a>\n</div>', '</a>\n</section>'), ('<div class="corpo" id="conteudo">', '<section class="corpo" id="conteudo">'), ('</button>\n</div>', '</button>\n</section>'), certa=False, porque=L("Uma `<section>` sem nome não vira região nenhuma. E mesmo com nome, não diria qual é o menu.", "A `<section>` with no name becomes no landmark at all. And even with one, it wouldn't say which is the menu.")),
         troca(L("Trocar os traços por bolinhas (•)", "Swap the dashes for bullets (•)"), ("<br>- ", "<br>• "), certa=False, porque=L("Fica mais bonito para quem vê. Para quem ouve, continua sendo um parágrafo só.", "It looks nicer. To listeners, it's still a single paragraph."))],
        [lei(L("Dá para saltar ao conteúdo principal", "You can jump to the main content"), existe={"papel": "main"}),
         lei(L("O menu é uma navegação", "The menu is navigation"), existe={"papel": "navigation"}),
         lei(L("O topo do site está marcado", "The top of the site is marked"), existe={"papel": "banner"}),
         lei(L("São dois itens, e isso é anunciado", "There are two items, and that's announced"), le="lista com 2 itens|list with 2 items"),
         amp(L("Nada fica cortado no zoom", "Nothing is cut when zoomed"), True, refluxo=True)],
        L("São três etiquetas trocadas e uma lista. Nenhuma linha de CSS mudou. Quem usa leitor de tela agora salta ao `<main>` com uma tecla e sabe de antemão que são dois documentos.", "Three tags swapped and one list. Not a line of CSS changed. Screen reader users now jump to `<main>` with one key and know in advance there are two documents."),
        dicas("Na Leitura, use “Só regiões” antes e depois.", "In Reading, use “Regions only” before and after.", "Qual etiqueta existe só para menus?", "Which tag exists just for menus?"), comeca="leitura", sem_css=True),
     corrigir(L("O Caio usa teclado e enxerga a tela: as regiões não servem para ele. Dê um **link de pular** que funcione", "Caio uses a keyboard and sees the screen: landmarks don't help him. Give him a **skip link** that works"),
        """<a class="pular" href="#principal">[[Pular para o conteúdo|Skip to content]]</a>
<nav>
  <a href="#">[[Serviços|Services]]</a> <a href="#">[[Obras|Works]]</a> <a href="#">[[Contato|Contact]]</a>
</nav>
<main id="conteudo">
  <h1>[[Segunda via da conta|Bill reprint]]</h1>
  <button>[[Emitir|Print]]</button>
</main>""", """.pular {
  position: absolute;
  left: -999px;
}""",
        [troca(L("Apontar o link para `#conteudo`", "Point the link to `#conteudo`"), ('href="#principal"', 'href="#conteudo"')),
         troca(L("Trazer o link para a tela quando ele recebe foco", "Bring the link on screen when it's focused"), ("", ".pular:focus {\n  left: 20px;\n  background: #fff;\n}", "css")),
         troca(L("Esconder o link de vez com `display: none`", "Hide the link for good with `display: none`"), ("left: -999px", "display: none", "css"), certa=False, porque=L("Com `display: none`, ele sai também da fila do Tab.", "With `display: none`, it leaves the Tab queue as well.")),
         troca(L("Dar `tabindex=\"1\"` ao botão Emitir, para ele vir primeiro", "Give the Print button `tabindex=\"1\"`, so it comes first"), ("<button>", '<button tabindex="1">'), certa=False, porque=L("O botão fura a fila, e o menu passa a vir depois do conteúdo. A ordem deixa de combinar com a tela.", "The button jumps the queue, and the menu now comes after the content. The order no longer matches the screen."))],
        [tec(L("O primeiro Tab para no link, e o Enter leva ao conteúdo", "The first Tab lands on the link, and Enter goes to the content"), tarefa=[["tab", 1], ["Enter"]], entao=[{"foco": "main"}]),
         ve(L("Com o foco nele, o link aparece", "When focused, the link shows up"), focoNaTela='a[href^="#"]:not([href="#"])', porque=L("Regra que falta: `.pular:focus`, com o link de volta à tela.", "Missing rule: `.pular:focus`, with the link back on screen.")),
         tec(L("Ninguém fura a fila do Tab", "Nothing jumps the Tab queue"), True, semTabindexPositivo=True)],
        L("O link estava lá, mas apontava para um id que não existe e nunca aparecia. Um atalho invisível para quem enxerga é um susto: o foco some da tela. A WCAG pede um jeito de pular blocos repetidos no critério 2.4.1.", "The link was there, but it pointed to an id that doesn't exist and never showed up. An invisible shortcut is a scare for people who can see: focus vanishes from the screen. WCAG asks for a way past repeated blocks in 2.4.1."),
        dicas("Compare o `href` do link com o `id` do `<main>`.", "Compare the link's `href` with the `id` of `<main>`.", "O que o CSS precisa fazer no momento em que o link recebe foco?", "What should the CSS do at the moment the link is focused?"), comeca="teclado")],
    escolha(L("O site novo tem dois menus: o principal e o de documentos. Os dois são `<nav>`. Quem ouve recebe “navegação” e “navegação”. O que falta?", "The new site has two menus: the main one and the documents one. Both are `<nav>`. Listeners get “navigation” and “navigation”. What's missing?"),
        [o("Trocar um deles por `<div>`, porque só pode existir um `<nav>`", "Swap one for a `<div>`, since there can only be one `<nav>`", "Pode haver vários. O que precisa ser único é o `<main>` visível.", "There can be several. What has to be unique is the visible `<main>`."),
         o("Dar um nome a cada `<nav>` com `aria-label`: “Principal” e “Documentos”", "Name each `<nav>` with `aria-label`: “Main”, “Documents”"),
         o("Pôr um título bem grande antes de cada menu, com o tamanho definido no CSS", "Put a very large title before each menu, sized in CSS", "Ajuda quem vê. A região continua sem nome.", "Helps people who see. The landmark still has no name.")],
        L("`<nav aria-label=\"Documentos\">` vira “navegação, Documentos”. Repare que o nome não repete a palavra “menu”: o papel já diz isso.", "`<nav aria-label=\"Documents\">` becomes “navigation, Documents”. Notice the name doesn't repeat “menu”: the role already says it."),
        dicas("Duas portas iguais: como diferenciar?", "Two identical doors: how do you tell them apart?", "Regiões também têm nome acessível.", "Landmarks have accessible names too.")),
    L("Marque topo, menu e conteúdo. Dê nome quando houver dois iguais. E ofereça um atalho que apareça para quem usa teclado.", "Mark the top, the menu and the content. Name them when there are two alike. And offer a shortcut that shows up for keyboard users."),
    [escolha(L("Por que usar `<ul>` e `<li>` em vez de digitar traços?", "Why use `<ul>` and `<li>` instead of typing dashes?"),
        [o("Porque os traços não aparecem em celulares mais antigos", "Because dashes don't show up on older phones", "Aparecem. O problema é outro.", "They do. The problem is elsewhere."),
         o("Porque o navegador não deixa estilizar parágrafos com traços", "Because browsers won't style paragraphs with dashes", "Deixa. A diferença não está no visual.", "They will. The difference isn't visual."),
         o("Porque a lista avisa quantos itens tem e em qual a pessoa está", "Because the list says how many items it has and which one you're on")],
        L("“Lista com 2 itens” prepara quem ouve e permite saltar a lista inteira.", "“List with 2 items” prepares listeners and lets them skip the whole list."),
        dicas("O que se ouve quando a lista é de verdade?", "What do you hear when the list is real?", "Pense em 40 itens em vez de 2.", "Think of 40 items instead of 2."))]))

M.append(missao("m02c", L("A tela diz uma ordem, o código diz outra", "The screen says one order, the code says another"), "lume",
    L("Fui eu. O protótipo tinha “Passo 1” à esquerda e “Passo 2” à direita, e inverti as colunas no CSS para ficar mais bonito. Na tela, perfeito. Aí a Íris me ligou perguntando por que a receita manda assar antes de misturar.",
      "It was me. The mockup had “Step 1” on the left and “Step 2” on the right, and I flipped the columns in CSS to make it look better. On screen, perfect. Then Íris called to ask why the recipe says to bake before mixing."),
    L("Leitor de tela e Tab seguem a **ordem do código**. O CSS pode pôr qualquer coisa em qualquer lugar (`order`, `row-reverse`, `grid-column`), e a tela passa a contar outra história.\n- Escreva o HTML na ordem em que faz sentido ler. Depois posicione.\n- **Tabela** serve para dados que se cruzam. O `<th>` diz de qual coluna ou linha é cada valor.\n- Uma página completa declara o **idioma** (`lang`) e tem **título da aba** (`<title>`): é o que a voz usa para pronunciar e o que se ouve primeiro.",
      "Screen readers and Tab follow the **code order**. CSS can put anything anywhere (`order`, `row-reverse`, `grid-column`), and then the screen tells another story.\n- Write the HTML in the order that makes sense to read. Then position it.\n- **Tables** are for data that crosses. `<th>` says which column or row each value belongs to.\n- A complete page declares its **language** (`lang`) and has a **tab title** (`<title>`): that's what the voice uses to pronounce, and what you hear first."),
    [T("Ordem de leitura", "Reading order", "A ordem em que o conteúdo está no código. É a que o teclado e a voz seguem.", "The order content has in the code. Keyboard and voice follow it."),
     T("Cabeçalho de tabela", "Table header", "`<th>`, com `scope=\"col\"` ou `scope=\"row\"`: liga cada valor ao que ele mede.", "`<th>`, with `scope=\"col\"` or `scope=\"row\"`: ties each value to what it measures.")],
    [corrigir(L("Faça a receita ser lida na ordem certa, sem mudar o que se vê", "Make the recipe read in the right order, without changing what you see"),
        """<h1>[[Pão de mel da Mel|Mel's honey bread]]</h1>
<div class="passos">
  <div class="p">2. [[Asse por 30 minutos.|Bake for 30 minutes.]] <button>[[Ligar o forno|Turn the oven on]]</button></div>
  <div class="p">1. [[Misture tudo na tigela.|Mix everything in the bowl.]] <button>[[Ver a medida|See the amounts]]</button></div>
</div>""", """.passos {
  display: flex;
  flex-direction: row-reverse;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 16px;
}
.p { border: 2px solid #22324f; padding: 12px; }""",
        [troca(L("Dar `tabindex=\"1\"` ao botão da medida e `tabindex=\"2\"` ao do forno", "Give the amounts button `tabindex=\"1\"` and the oven one `tabindex=\"2\"`"), ("<button>[[Ver a medida|See the amounts]]", '<button tabindex="1">[[Ver a medida|See the amounts]]'), ("<button>[[Ligar o forno|Turn the oven on]]", '<button tabindex="2">[[Ligar o forno|Turn the oven on]]'), certa=False, porque=L("Arruma o Tab desta tela e deixa a leitura errada. E qualquer outro controle da página agora vem depois desses dois.", "It fixes Tab on this screen and leaves the reading wrong. And every other control on the page now comes after these two.")),
         troca(L("No HTML, pôr o passo 1 antes do passo 2", "In the HTML, put step 1 before step 2"), ("""  <div class="p">2. [[Asse por 30 minutos.|Bake for 30 minutes.]] <button>[[Ligar o forno|Turn the oven on]]</button></div>
  <div class="p">1. [[Misture tudo na tigela.|Mix everything in the bowl.]] <button>[[Ver a medida|See the amounts]]</button></div>""", """  <div class="p">1. [[Misture tudo na tigela.|Mix everything in the bowl.]] <button>[[Ver a medida|See the amounts]]</button></div>
  <div class="p">2. [[Asse por 30 minutos.|Bake for 30 minutes.]] <button>[[Ligar o forno|Turn the oven on]]</button></div>""")),
         troca(L("No CSS, trocar `row-reverse` por `row`, com os itens a partir da esquerda", "In the CSS, change `row-reverse` to `row`, with items starting from the left"), ("row-reverse", "row", "css"), ("justify-content: flex-end", "justify-content: flex-start", "css"))],
        [lei(L("O passo 1 é lido antes do passo 2", "Step 1 is read before step 2"), le="1\\. .*¦.*2\\. "),
         tec(L("O Tab passa pela medida e depois pelo forno", "Tab goes to the amounts, then to the oven"), ordem=[L("medida", "amounts"), L("forno", "oven")]),
         tec(L("Sem furar a fila do Tab", "Without jumping the Tab queue"), True, semTabindexPositivo=True),
         ve(L("Na tela, a ordem também é 1, 2", "On screen, the order is 1, 2 as well"), ordemNaTela=["^1\\.", "^2\\."])],
        L("Com o HTML na ordem certa, o CSS não precisa inverter nada. É o critério 1.3.2 da WCAG, Sequência com significado. Se você precisa de `order` para a tela fazer sentido, o HTML está pedindo para mudar.", "With the HTML in the right order, CSS has nothing to flip. This is WCAG 1.3.2, Meaningful Sequence. If you need `order` for the screen to make sense, the HTML is asking to change."),
        dicas("A Íris ouve o código. Em que ordem ele está?", "Íris hears the code. What order is it in?", "São duas mudanças que andam juntas: o HTML e o CSS que invertia.", "Two changes go together: the HTML, and the CSS that flipped it."), comeca="leitura"),
     corrigir(L("Esta é a página **inteira**. Dê a ela idioma e título da aba, e faça a tabela dizer de quem é cada horário", "This is the **whole** page. Give it a language and a tab title, and make the table say what each time belongs to"),
        """<html>
<body>
  <h1>[[Balsa do lago|Lake ferry]]</h1>
  <table>
    <tr><td></td><td>[[Ida|Out]]</td><td>[[Volta|Back]]</td></tr>
    <tr><td>[[Sábado|Saturday]]</td><td>8h</td><td>17h</td></tr>
    <tr><td>[[Domingo|Sunday]]</td><td>9h</td><td>15h</td></tr>
  </table>
</body>
</html>""", "td, th { border: 1px solid #777; padding: 8px 14px; }",
        [troca(L("Declarar o idioma no `<html>`", "Declare the language on `<html>`"), ("<html>", '<html lang="[[pt-BR|en]]">')),
         troca(L("Pôr `<title>` com o assunto da página", "Add a `<title>` with the page subject"), ("<body>", "<title>[[Horários da balsa|Ferry times]]</title>\n<body>")),
         troca(L("Trocar os cabeçalhos por `<th>` com `scope`", "Turn the headers into `<th>` with `scope`"), ("<td>[[Ida|Out]]</td><td>[[Volta|Back]]</td>", '<th scope="col">[[Ida|Out]]</th><th scope="col">[[Volta|Back]]</th>'), ("<td>[[Sábado|Saturday]]</td>", '<th scope="row">[[Sábado|Saturday]]</th>'), ("<td>[[Domingo|Sunday]]</td>", '<th scope="row">[[Domingo|Sunday]]</th>')),
         troca(L("Deixar os cabeçalhos em negrito com `<strong>`", "Make the headers bold with `<strong>`"), ("<td>[[Ida|Out]]</td>", "<td><strong>[[Ida|Out]]</strong></td>"), ("<td>[[Volta|Back]]</td>", "<td><strong>[[Volta|Back]]</strong></td>"), certa=False, porque=L("Negrito é destaque. A tabela continua sem dizer que “8h” é a ida de sábado.", "Bold is emphasis. The table still doesn't say that “8h” is Saturday's trip out."))],
        [lei(L("O idioma está declarado", "The language is declared"), idioma=B("[[pt|en]]")),
         lei(L("A aba tem um título que diz o assunto", "The tab has a title that says the subject"), tituloDaAba=B("[[balsa|ferry]]")),
         lei(L("Cada horário é lido com o dia e o sentido", "Each time is read with its day and direction"), le=B("[[Sábado, Ida: 8h|Saturday, Out: 8h]]"))],
        L("Sem `lang`, a voz pode ler português com sotaque de inglês. Sem `<title>`, quem tem vinte abas abertas ouve um endereço. E a tabela, com `<th>`, responde “Sábado, Ida: 8h” em vez de “8h” solto. Em fevereiro de 2026, 13,5% das páginas iniciais mais visitadas não declaravam o idioma.", "Without `lang`, the voice may read one language with another's accent. Without `<title>`, someone with twenty tabs open hears an address. And with `<th>`, the table answers “Saturday, Out: 8h” instead of a loose “8h”. In February 2026, 13.5% of the most visited home pages didn't declare a language."),
        dicas("São três buracos: no `<html>`, antes do corpo e na tabela.", "There are three gaps: on `<html>`, before the body and in the table.", "Na Leitura, vá até “8h”. De que dia é?", "In Reading, go to “8h”. Which day is it?"), comeca="leitura", sem_css=True)],
    escolha(L("Uma página em português cita uma frase inteira em inglês. O que fazer para a voz não atropelar a frase?", "A page in Portuguese quotes a whole sentence in English. How do you keep the voice from mangling it?"),
        [o("Mudar o `lang` da página para inglês, que as vozes conhecem melhor", "Change the page's `lang` to English, which voices know better", "Aí todo o português sai com voz inglesa.", "Then all the Portuguese comes out in an English voice."),
         o("Escrever a frase com a grafia do som, para a voz em português acertar", "Spell the sentence the way it sounds, so the Portuguese voice gets it right", "Quem lê em braille, ou com os olhos, recebe uma palavra que não existe.", "People reading in braille, or by eye, get words that don't exist."),
         o("Marcar só o trecho com `lang=\"en\"`, para a voz trocar ali e voltar", "Mark just that passage with `lang=\"en\"`, so the voice switches")],
        L("O `lang` vale para qualquer elemento. A voz muda só naquele pedaço. Nomes próprios e palavras já adotadas, como “software”, não precisam.", "`lang` works on any element. The voice changes only for that piece. Proper names and adopted words, like “software” in Portuguese, don't need it."),
        dicas("O idioma da página está certo. E o do trecho?", "The page language is right. What about the passage?", "O atributo cabe em qualquer etiqueta.", "The attribute fits on any tag.")),
    L("Escreva o HTML na ordem de ler e use o CSS só para posicionar. Declare o idioma, dê título à aba e cabeçalho à tabela.", "Write the HTML in reading order and use CSS only to position. Declare the language, title the tab and give tables headers."),
    [escolha(L("O designer quer a foto antes do texto só no computador. O texto faz sentido primeiro. Como escrever?", "The designer wants the photo before the text on desktop only. The text makes sense first. How do you write it?"),
        [o("Foto primeiro no HTML, e texto com `tabindex`", "Photo first in the HTML, and text with `tabindex`", "O `tabindex` não muda a ordem de leitura.", "`tabindex` doesn't change reading order."),
         o("Texto primeiro no HTML, e posição no CSS", "Text first in the HTML, position in the CSS"),
         o("Duas versões da página, uma com cada ordem, para cada tamanho de tela", "Two versions of the page, one per order, for each screen size", "Dobra o trabalho, e quem ouve no computador recebe a ordem ruim.", "Twice the work, and desktop listeners get the bad order.")],
        L("A ordem do código é a da leitura. Como a foto não é uma etapa nem um controle, mudar o lugar dela na tela não confunde ninguém.", "Code order is reading order. Since the photo isn't a step or a control, moving it on screen confuses no one."),
        dicas("Qual ordem a voz segue?", "Which order does the voice follow?", "Primeiro faça sentido, depois posicione.", "Make sense first, position later."))]))

# ================= 03 Tinta =================
M.append(missao("m03a", L("O cinza elegante", "The elegant grey"), "lume",
    L("Eu amava cinza-claro. Parecia caro. Aí fui ler o meu próprio cartaz no sol do meio-dia e não consegui. Se eu, que desenhei, não consegui ler, quem consegue? Hoje eu meço antes de me apaixonar.",
      "I loved light grey. It looked expensive. Then I tried to read my own poster in the midday sun and couldn't. If I, who designed it, couldn't read it, who can? These days I measure before I fall in love."),
    L("**Contraste** é a diferença de luz entre o texto e o fundo, medida de 1 (igual) a 21 (preto no branco). A WCAG 2.2, no nível AA, pede:\n- **4,5 para 1** em texto comum.\n- **3 para 1** em texto grande: a partir de 24 px, ou de 18,66 px em negrito.\n- **3 para 1** em ícones que informam, contornos de campo e indicador de foco.\nA conta usa só a luz de cada cor. Por isso dá para acertar pelo número, sem confiar no olho. Em 2026, contraste baixo foi a falha mais comum da web: estava em 83,9% das páginas iniciais analisadas pela WebAIM.",
      "**Contrast** is the difference in light between text and background, measured from 1 (the same) to 21 (black on white). WCAG 2.2, at level AA, asks for:\n- **4.5 to 1** for regular text.\n- **3 to 1** for large text: from 24 px, or from 18.66 px in bold.\n- **3 to 1** for icons that carry information, field outlines and focus indicators.\nThe sum uses how much light each colour gives, not the colour itself. So you can get it right by the number, without trusting your eye. In 2026, low contrast was the web's most common failure: it was on 83.9% of the home pages WebAIM tested."),
    [T("Razão de contraste", "Contrast ratio", "(luz da mais clara + 0,05) ÷ (luz da mais escura + 0,05). Vai de 1 a 21.", "(light of the lighter + 0.05) ÷ (light of the darker + 0.05). Goes from 1 to 21."),
     T("WCAG", "WCAG", "Diretrizes internacionais de acessibilidade para conteúdo web, do W3C. A versão atual é a 2.2, com níveis A, AA e AAA.", "The W3C's international guidelines for web content accessibility. The current version is 2.2, with levels A, AA and AAA.")],
    [classificar(L("Qual é o mínimo para cada peça do cartaz, no nível AA?", "What's the minimum for each piece of the poster, at level AA?"),
        [("45", L("4,5 para 1", "4.5 to 1")), ("3", L("3 para 1", "3 to 1")), ("0", L("Não tem mínimo", "No minimum"))],
        [(L("Parágrafo de 16 px", "A 16 px paragraph"), "45"), (L("Título de 32 px", "A 32 px heading"), "3"), (L("Contorno do campo de busca", "The outline of the search field"), "3"),
         (L("Texto em negrito de 16 px", "16 px bold text"), "45"), (L("Marca d’água decorativa no fundo", "A decorative watermark in the background"), "0")],
        L("Negrito só conta como “grande” a partir de 18,66 px. Logotipo, decoração e controle desativado ficam fora da regra, mas cuidado: se a pessoa precisa ler, não é decoração.", "Bold only counts as “large” from 18.66 px. Logos, decoration and disabled controls are exempt, but careful: if people need to read it, it isn't decoration."),
        dicas("Separe primeiro o que é texto do que é forma.", "First separate what's text from what's a shape.", "16 px é texto comum, mesmo em negrito.", "16 px is regular text, even in bold.")),
     contraste(L("Acerte as três cores pelo número, ficando **perto** do tom que o Lume escolheu", "Get the three colours right by the number, staying **close** to the shade Lume chose"),
        [cor(L("Texto do cartaz", "Poster text"), "#ffffff", "#949494", 4.5, L("Feira no sábado, às 8h", "Market on Saturday, 8 am"), "#6c6c6c", perto=60, longe=L("Passou no mínimo, mas o tom do Lume sumiu. Dá para chegar mais perto.", "It clears the minimum, but Lume's shade is gone. You can get closer.")),
         cor(L("Texto claro no fundo azul", "Light text on the blue background"), "#4a6490", "#b8c4da", 4.5, L("Entrada livre", "Free entry"), "#e0ecff", perto=60, longe=L("Passou no mínimo, mas ficou longe do tom original.", "It clears the minimum, but it's far from the original shade.")),
         cor(L("Contorno do campo", "Field outline"), "#ffffff", "#cccccc", 3, L("Seu nome", "Your name"), "#8c8c8c", perto=80, longe=L("Ficou pesado. O contorno só precisa de 3.", "That's heavy. The outline needs 3, not 10."), borda=True)],
        L("No branco, quem precisa escurecer é o texto. No azul, o texto precisa clarear. Contraste é sempre de um par: a mesma cor passa num fundo e falha no outro.", "On white, the text has to get darker. On blue, it has to get lighter. Contrast always belongs to a pair: the same colour passes on one background and fails on another."),
        dicas("Use Escurecer e Clarear e observe o número.", "Use Darker and Lighter and watch the number.", "No fundo azul, tente para o lado claro.", "On the blue background, go towards light."))],
    escolha(L("O texto branco fica em cima de uma foto que troca todo dia. Num dia de neve, ele some. O que garante a leitura?", "White text sits on a photo that changes daily. On a snowy day, it vanishes. What guarantees it can be read?"),
        [o("Escolher só fotos escuras e pedir atenção a quem publica", "Pick only dark photos and ask whoever publishes to be careful", "Funciona até o dia em que alguém esquecer.", "It works until the day someone forgets."),
         o("Uma faixa de cor lisa atrás do texto, igual em qualquer foto", "A strip of solid colour behind the text, on any photo"),
         o("Um sombreado fino em volta das letras, na mesma cor da foto", "A thin shadow around the letters, in the photo's own colour", "Se a sombra tem a cor da foto, a letra some junto.", "If the shadow matches the photo, the letters vanish with it.")],
        L("Com a faixa, o par texto e fundo é sempre o mesmo, e dá para medir uma vez só. É o que este jogo faz: relevo só no cenário, texto só em papel liso.", "With the strip, the text and background pair is always the same, and you measure it once. This game does the same: relief only in the scenery, text only on smooth paper."),
        dicas("Com a foto mudando, contra o que você mede?", "With the photo changing, what do you measure against?", "Faça o fundo do texto parar de mudar.", "Make the text's background stop changing.")),
    L("Meça sempre o par de cores. 4,5 para texto, 3 para texto grande, ícone e contorno.", "Measure the pair, not the colour. 4.5 for text, 3 for large text, icons and outlines."),
    [escolha(L("Um texto de 16 px tem contraste de 3,2 para 1. E agora?", "16 px text has a contrast of 3.2 to 1. What now?"),
        [o("Falha, porque texto desse tamanho precisa de 4,5 para 1", "It fails, because text that size needs 4.5 to 1"), o("Passa, porque está acima de 3 para 1, o mínimo para textos", "It passes, since it's above 3 to 1, the minimum for text", "3 vale para texto grande. Este tem 16 px.", "3 is for large text. This one is 16 px."), o("Passa se for negrito, que conta como texto grande em qualquer tamanho", "It passes if it's bold, which counts as large text at any size", "Negrito só vira “grande” a partir de 18,66 px.", "Bold only becomes “large” from 18.66 px.")],
        L("Aumentar a letra para 24 px também resolveria: o mínimo cairia para 3.", "Raising the text to 24 px would work too: the minimum would drop to 3."),
        dicas("16 px é texto comum ou grande?", "Is 16 px regular or large text?", "Comum: 4,5.", "Regular: 4.5."))]))

M.append(missao("m03b", L("Vermelho, e daí?", "Red, so what?"), "lume",
    L("O mapa do metrô da gruta usa vermelho para estação fechada e verde para aberta. Um vizinho daltônico passou vinte minutos numa estação fechada. Ele leu o mapa direito. O mapa é que só falava uma língua.",
      "The cave underground map uses red for closed stations and green for open ones. A colour-blind neighbour waited twenty minutes at a closed station. He read the map correctly. The map only spoke one language."),
    L("A cor pode **reforçar** uma informação, mas não pode ser a única a dizer.\n- Some para quem é daltônico, para quem ouve a página, na impressão em preto e no sol.\n- Junte um segundo sinal: palavra, ícone, traço, forma.\n- **Link no meio do texto** também conta: se só a cor mostra que é link, sublinhe.\nE o texto pede ar: linhas com 1,5 vez o tamanho da letra, colunas de até uns 80 caracteres e alinhamento à esquerda ajudam muita gente, inclusive quem tem dislexia ou usa zoom.",
      "Colour can **reinforce** information, but it can't be the only thing saying it.\n- It's lost on people who are colour-blind, on listeners, on black-and-white prints and in the sun.\n- Add a second signal: a word, an icon, a line, a shape.\n- **Links inside text** count too: if only colour shows it's a link, underline it.\nAnd text needs air: line spacing of 1.5, columns of up to about 80 characters and left alignment help many people, including those with dyslexia or using zoom."),
    [T("Daltonismo", "Colour blindness", "Jeito diferente de perceber cores, em geral vermelho e verde. Atinge perto de 1 em cada 12 homens de origem europeia e 1 em cada 200 mulheres.", "A different way of perceiving colour, usually red and green. It affects about 1 in 12 men of European descent and 1 in 200 women."),
     T("Entrelinha", "Line spacing", "`line-height`: a distância entre uma linha e a outra.", "`line-height`: the distance between one line and the next.")],
    [multipla(L("Em quais destes casos a informação **some** para quem não distingue a cor?", "In which of these cases is the information **lost** if you can't tell the colour?"),
        [(L("“Os campos em vermelho são obrigatórios.”", "“Fields in red are required.”"), True), (L("Estação fechada com um ✕ vermelho e a palavra “fechada”", "A closed station with a red ✕ and the word “closed”"), False),
         (L("Gráfico com três linhas de cores diferentes e legenda de quadradinhos coloridos", "A chart with three lines in different colours and a legend of coloured squares"), True), (L("Link azul e sublinhado no meio do parágrafo", "A blue, underlined link inside a paragraph"), False),
         (L("Dia livre em verde e dia lotado em vermelho, sem outra marca", "Free days in green and full days in red, with no other mark"), True)],
        L("Nos dois casos que ficam de fora há um segundo sinal: o ✕ com a palavra, e o sublinhado. No gráfico, dê nome a cada linha ou use traços diferentes.", "The two you leave out have a second signal: the ✕ with the word, and the underline. In the chart, label each line or use different strokes."),
        dicas("Imagine cada um impresso em preto.", "Picture each one printed in black.", "Se sobra um sinal, a informação não sumiu.", "If a signal is left, the information isn't lost.")),
     corrigir(L("Faça o aviso de estações funcionar sem depender da cor, e dê ar ao texto", "Make the station notice work without relying on colour, and give the text some air"),
        """<h1>[[Linha do lago|Lake line]]</h1>
<ul>
  <li class="f">[[Cascata|Waterfall]]</li>
  <li class="a">[[Mirante|Lookout]]</li>
  <li class="f">[[Jardim|Garden]]</li>
</ul>
<p class="tx">[[As estações em obras voltam em março. Enquanto isso, a balsa faz o mesmo trajeto, de hora em hora, e aceita o mesmo bilhete. Veja os|The stations under repair reopen in March. Until then, the ferry covers the same route, every hour, and takes the same ticket. See the]] <a href="#">[[horários da balsa|ferry times]]</a> [[antes de sair.|before you leave.]]</p>""",
        """.f { color: #b3261e; }
.a { color: #1e6b34; }
.tx { line-height: 1.1; text-align: justify; }
.tx a { color: #22324f; text-decoration: none; }""",
        [troca(L("Escrever “fechada” ou “aberta” ao lado de cada estação", "Write “closed” or “open” next to each station"), ("[[Cascata|Waterfall]]</li>", "[[Cascata: fechada|Waterfall: closed]]</li>"), ("[[Mirante|Lookout]]</li>", "[[Mirante: aberta|Lookout: open]]</li>"), ("[[Jardim|Garden]]</li>", "[[Jardim: fechada|Garden: closed]]</li>")),
         troca(L("Deixar o vermelho e o verde mais vivos", "Make the red and green brighter"), ("#b3261e", "#ff0000", "css"), ("#1e6b34", "#00a000", "css"), certa=False, porque=L("Mais viva, a cor continua sendo o único sinal. E o contraste ainda piorou.", "Brighter, colour is still the only signal. And contrast got worse.")),
         troca(L("Sublinhar o link dentro do texto", "Underline the link inside the text"), ("text-decoration: none", "text-decoration: underline", "css")),
         troca(L("Entrelinha de 1,5 e texto alinhado à esquerda", "Line spacing of 1.5 and left-aligned text"), ("line-height: 1.1; text-align: justify", "line-height: 1.5; text-align: left", "css"))],
        [lei(L("Quem ouve sabe quais estão fechadas", "Listeners know which ones are closed"), visto=True, le=L("^(?!.*mirante\\W{1,4}fechada)(.*(cascata.{0,12}fechada|fechada.{0,12}cascata).*(jardim.{0,12}fechada|fechada.{0,12}jardim)|.*fechadas?.*cascata.*jardim.*abertas?.*mirante|.*abertas?.*mirante.*fechadas?.*cascata.*jardim)", "^(?!.*lookout\\W{1,4}closed)(.*(waterfall.{0,12}closed|closed.{0,12}waterfall).*(garden.{0,12}closed|closed.{0,12}garden)|.*closed.*waterfall.*garden.*open.*lookout|.*open.*lookout.*closed.*waterfall.*garden)")),
         ve(L("O link se destaca sem depender da cor", "The link stands out without relying on colour"), destacado=".tx a"),
         ve(L("A entrelinha é de pelo menos 1,5", "Line spacing is at least 1.5"), entrelinha=".tx", min=1.5),
         ve(L("O texto não está justificado", "The text isn't justified"), alinhado=".tx"),
         ve(L("Os nomes das estações têm contraste de 4,5", "Station names have 4.5 contrast"), True, contraste="li", min=4.5)],
        L("A cor ficou: ela ajuda quem a percebe. A palavra faz o resto do trabalho. São os critérios 1.4.1, Uso de cor, e 1.4.12, Espaçamento de texto, que pede que a página aguente a pessoa aumentar a entrelinha por conta própria.", "The colour stayed: it helps those who perceive it. The word does the rest. These are 1.4.1, Use of Color, and 1.4.12, Text Spacing, which asks that the page survive people increasing the spacing themselves."),
        dicas("Na Leitura, dá para saber quais estações estão fechadas?", "In Reading, can you tell which stations are closed?", "São três consertos: a palavra, o link e o parágrafo.", "There are three fixes: the word, the link and the paragraph."))],
    escolha(L("O gráfico de vendas tem quatro linhas, e o cliente quer manter as quatro cores. Qual mudança resolve mais?", "The sales chart has four lines, and the client wants to keep all four colours. Which change helps the most?"),
        [o("Trocar para cores “seguras para daltônicos” e manter a legenda de quadradinhos", "Switch to “colour-blind safe” colours and keep the legend of squares", "Ajuda a separar, mas quem imprime em preto ainda fica sem saber qual é qual.", "It helps tell them apart, but on a black-and-white print you still can't tell which is which."),
         o("Escrever o nome na ponta de cada linha, e manter as cores de sempre", "Write the name at the end of each line, and keep the usual colours"),
         o("Aumentar a legenda e pôr um fundo branco atrás dela, para chamar atenção", "Make the legend bigger with a white background, so it stands out", "A legenda maior ainda depende de casar cores.", "A bigger legend still relies on matching colours.")],
        L("Com o nome na ponta, ninguém precisa ir e voltar à legenda. Fica mais rápido também para quem distingue todas as cores.", "With the name at the end, no one has to go back and forth to the legend. It's faster for people who can tell every colour, too."),
        dicas("O que continua valendo numa impressão em preto?", "What still works on a black-and-white print?", "Leve a informação até a linha.", "Bring the information to the line.")),
    L("A cor reforça, nunca diz sozinha. E texto precisa de ar: 1,5 de entrelinha, à esquerda.", "Colour reinforces, never speaks alone. And text needs air: 1.5 line spacing, left-aligned."),
    [escolha(L("Um campo com erro ganhou borda vermelha **e** a mensagem “Informe o CEP”. Está bom?", "A field with an error got a red border **and** the message “Enter your postcode”. Is that fine?"),
        [o("Não: vermelho não deve aparecer em formulários", "No: red shouldn't appear in forms", "Pode aparecer, desde que não esteja sozinho.", "It can, as long as it isn't alone."),
         o("Não: a mensagem deveria ser vermelha também", "No: the message should be red too", "A cor da mensagem não muda a informação.", "The colour of the message doesn't change the information."),
         o("Sim: a palavra diz, a cor reforça", "Yes: the word says it, colour backs it up")],
        L("Dois sinais: se um falha, o outro fica.", "Two signals: if one fails, the other stays."),
        dicas("Apague a cor na imaginação.", "Remove the colour in your head.", "Ainda dá para entender?", "Can you still understand it?"))]))

M.append(missao("m03c", L("O quadro de horários a 400%", "The timetable at 400%"), "caio",
    L("Aumentei a tela para 400% para ler os horários da balsa. O cabeçalho ficou colado no alto e comeu metade do que eu via. A linha ia embora para a direita, e o último horário estava cortado. Perdi a balsa. O frete da próxima, adivinha.",
      "I zoomed to 400% to read the ferry times. The header stuck to the top and ate half of what I could see. The line ran off to the right, and the last time was cut. I missed the ferry. Guess what the next one costs to ship."),
    L("Numa tela de 1280 pixels, zoom de **400%** deixa **320** para a página. O conteúdo precisa se rearrumar em uma coluna, sem rolagem para os lados. É o **refluxo** (critério 1.4.10).\nO que costuma quebrar:\n- **Largura fixa** em pixels: troque por `max-width`.\n- **Altura fixa** com `overflow: hidden`: o texto cresce e é cortado. Use `min-height`.\n- **Barra presa** (`position: sticky` ou `fixed`): cobre a tela pequena.\nTabela grande pode rolar para o lado, desde que role **sozinha**, dentro da própria caixa.",
      "On a 1280-pixel screen, **400%** zoom leaves **320** for the page. Content has to rearrange into one column, with no sideways scrolling. That's **reflow** (1.4.10).\nWhat usually breaks:\n- **Fixed width** in pixels: use `max-width` instead.\n- **Fixed height** with `overflow: hidden`: text grows and gets cut. Use `min-height`.\n- **Sticky bars** (`position: sticky` or `fixed`): they cover a small screen.\nA big table may scroll sideways, as long as it scrolls **on its own**, inside its own box."),
    [T("Refluxo (reflow)", "Reflow", "O conteúdo se rearruma numa coluna quando a tela fica estreita, sem perder nada.", "Content rearranges into one column when the screen gets narrow, without losing anything."),
     T("Unidade relativa", "Relative unit", "`rem`, `em`, `%`: acompanham o tamanho de letra ou a largura de quem usa.", "`rem`, `em`, `%`: follow the user's text size or width.")],
    [numero(L("O monitor do Caio tem **1536** pixels de largura. Com zoom de 400%, quantos pixels sobram para a página?", "Caio's monitor is **1536** pixels wide. At 400% zoom, how many pixels are left for the page?"), 384,
        L("1536 ÷ 4 = 384. É a largura de um celular. Por isso, uma página que funciona bem no celular costuma aguentar o zoom no computador.", "1536 ÷ 4 = 384. That's the width of a phone. So a page that works well on phones usually survives zoom on a computer."),
        dicas("400% quer dizer quatro vezes maior.", "400% means four times as big.", "Se cada coisa ocupa quatro vezes mais, cabe um quarto.", "If everything takes four times the space, a quarter fits."), unidade="px", rotulo=L("Largura que sobra", "Width left")),
     corrigir(L("Faça o quadro de horários funcionar a 400%, sem perder nenhum horário", "Make the timetable work at 400%, without losing a single time"),
        """<header class="barra">[[Balsas da Gruta|Cave Ferries]]<br>[[Compre com antecedência e chegue quinze minutos antes|Book ahead and arrive fifteen minutes early]]</header>
<main class="folha">
  <h1>[[Horários de hoje|Today's times]]</h1>
  <p class="aviso">[[Atenção: por causa da chuva, a balsa das 15h sai do cais norte. Leve o bilhete impresso ou no celular.|Attention: because of the rain, the 3 pm ferry leaves from the north pier. Bring your ticket, printed or on your phone.]]</p>
  <div class="quadro">
    <table>
      <tr><th scope="col">[[Cais|Dock]]</th><th scope="col">[[Manhã|Morning]]</th><th scope="col">[[Almoço|Midday]]</th><th scope="col">[[Tarde|Afternoon]]</th></tr>
      <tr><th scope="row">[[Norte|North]]</th><td>08:00</td><td>12:00</td><td>15:00</td></tr>
      <tr><th scope="row">[[Sul|South]]</th><td>09:30</td><td>13:30</td><td>17:00</td></tr>
    </table>
  </div>
</main>""", """.barra {
  position: sticky;
  top: 0;
  background: #22324f;
  color: #fff;
  padding: 24px;
}
.folha { width: 720px; }
.aviso {
  height: 48px;
  overflow: hidden;
  background: #f1dc9a;
  padding: 6px;
}
th, td { border: 1px solid #777; padding: 10px 18px; }""",
        [troca(L("Trocar a largura fixa por `max-width: 720px`", "Swap the fixed width for `max-width: 720px`"), (".folha { width: 720px; }", ".folha { max-width: 720px; }", "css")),
         troca(L("Trocar a altura fixa do aviso por `min-height`", "Swap the notice's fixed height for `min-height`"), ("  height: 48px;\n  overflow: hidden;", "  min-height: 48px;", "css")),
         troca(L("Deixar só a tabela rolar, com `overflow-x: auto` na caixa dela", "Let only the table scroll, with `overflow-x: auto` on its box"), ("", ".quadro { overflow-x: auto; }", "css")),
         troca(L("Soltar a barra do alto: `position: static`", "Unpin the top bar: `position: static`"), ("position: sticky", "position: static", "css")),
         troca(L("Esconder as colunas que não cabem com `overflow: hidden` na página", "Hide the columns that don't fit with `overflow: hidden` on the page"), ("", "body { overflow: hidden; }\n.quadro { overflow: hidden; }", "css"), certa=False, porque=L("A rolagem some, e os horários da tarde somem junto.", "The scrolling is gone, and so are the afternoon times.")),
         troca(L("Diminuir a letra da tabela para 6 px", "Shrink the table text to 6 px"), ("", "table { font-size: 6px; }", "css"), certa=False, porque=L("Quem pediu 400% pediu letra grande.", "Someone who asked for 400% asked for big text."))],
        [amp(L("Nada sai da tela nem é cortado em 320 px", "Nothing leaves the screen or gets cut at 320 px"), refluxo=True),
         amp(L("A barra do alto não cobre a tela pequena", "The top bar doesn't cover a small screen"), naoPresa=".barra", porque=L("São 120 pixels de barra numa janela que, a 400%, tem uns 200 de altura. Solte a barra, ao menos nas telas pequenas.", "That's a 120-pixel bar in a window that, at 400%, is about 200 tall. Unpin it, at least on small screens.")),
         lei(L("Os seis horários continuam na página", "All six times are still on the page"), True, le="08:00.*12:00.*15:00.*09:30.*13:30.*17:00"),
         ve(L("A letra da tabela continua legível", "The table text is still readable"), True, letra="td, th"),
         lei(L("O aviso da balsa continua à vista e na leitura", "The ferry notice is still in view and in the reading"), True, visto=True, le=L("cais norte", "north"))],
        L("A tabela pode rolar porque depende das duas direções para fazer sentido; o texto em volta, não. E a barra presa pode voltar nas telas altas, com `@media (min-height: 600px)`.", "The table may scroll because it needs both directions to make sense; the text around it doesn't. And the sticky bar can come back on tall screens, with `@media (min-height: 600px)`."),
        dicas("Na passagem Ampliada, leia o que a frase debaixo da página acusa.", "In the Zoomed in passage, read what the sentence under the page reports.", "São quatro culpados, todos no CSS: largura, altura, tabela e barra.", "There are four culprits, all in the CSS: width, height, table and bar."), comeca="ampliada")],
    corrigir(L("Página nova: o cartão da biblioteca. Dois problemas de Tinta no mesmo cartão. Ache e conserte", "New page: the library card. Two Ink problems in the same card. Find and fix them"),
        """<section class="cartao" aria-label="[[Empréstimo|Loan]]">
  <h1>[[O morcego e a lua|The bat and the moon]]</h1>
  <p class="prazo">[[Devolver até sexta-feira, no balcão do segundo andar|Return by Friday, at the second floor desk]]</p>
  <button>[[Renovar|Renew]]</button>
</section>""", """.cartao {
  width: 480px;
  border: 2px solid #22324f;
  padding: 16px;
}
.prazo { color: #a89f8c; }
button { padding: 10px 20px; background: #22324f; color: #fff; border: 0; }""",
        [troca(L("Escurecer o prazo para `#6b6352`", "Darken the deadline to `#6b6352`"), ("#a89f8c", "#6b6352", "css")),
         troca(L("Aumentar a letra do botão", "Make the button text bigger"), ("button { ", "button { font-size: 22px; ", "css"), certa=False, porque=L("O botão já estava bom. Percorra a Ampliada.", "The button was already fine. Walk through Zoomed in.")),
         troca(L("Trocar `width` por `max-width`", "Swap `width` for `max-width`"), ("width: 480px", "max-width: 480px", "css"))],
        [ve(L("O prazo tem contraste de 4,5", "The deadline has 4.5 contrast"), contraste=".prazo", min=4.5),
         lei(L("O prazo continua à vista e na leitura", "The deadline is still in view and in the reading"), True, visto=True, le=L("sexta-feira", "friday")),
         amp(L("O cartão cabe em 320 px", "The card fits in 320 px"), refluxo=True)],
        L("A informação mais importante do cartão era a mais apagada. Acontece muito: o detalhe “secundário” no desenho é o que a pessoa veio procurar.", "The card's most important information was the faintest. It happens a lot: what's “secondary” in the design is what people came for."),
        dicas("Um problema aparece na Visual; o outro, na Ampliada.", "One problem shows up in Visual; the other, in Zoomed in.", "Meça o prazo no branco e olhe a largura do cartão.", "Measure the deadline on white and look at the card's width."), comeca="visual"),
    L("A 400%, sobram 320 pixels. Largura máxima em vez de fixa, altura mínima em vez de fixa, e só a tabela rola.", "At 400%, 320 pixels are left. Maximum width instead of fixed, minimum height instead of fixed, and only the table scrolls."),
    [escolha(L("Um aviso com `height: 40px` e `overflow: hidden` fica cortado no zoom. Qual é o conserto?", "A notice with `height: 40px` and `overflow: hidden` gets cut when zoomed. What's the fix?"),
        [o("Diminuir a letra até o texto caber nos 40 pixels", "Shrink the text until it fits in 40 pixels", "Quem ampliou queria o contrário.", "People who zoomed wanted the opposite."),
         o("Trocar por `min-height: 40px`, para a caixa crescer com o texto", "Switch to `min-height: 40px`, so the box grows with the text"),
         o("Impedir o zoom com `user-scalable=no`, para o desenho não quebrar", "Block zooming with `user-scalable=no`, so the design doesn't break", "Aí a barreira vira uma parede.", "Then the barrier becomes a wall.")],
        L("A caixa passa a crescer com o texto.", "The box now grows with the text."),
        dicas("A caixa precisa poder crescer.", "The box needs to be able to grow.", "Um mínimo resolve.", "A minimum, not an exact value."))], desafio=True))
