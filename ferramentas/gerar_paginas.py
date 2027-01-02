"""Gera as páginas do Bat.a11y a partir do conteúdo: index.html (a casca do jogo), ementa/, aulas/ e 404.html.
As páginas estáticas trazem português e inglês (data-l); js/pagina.js mostra o idioma escolhido. Sem JavaScript, fica o português.
Uso: python3 ferramentas/gerar_paginas.py [--conferir]"""
import html, json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
S = json.loads((RAIZ / "conteudo/site.json").read_text(encoding="utf-8"))["mundos"]
V = 1  # versão do CSS: suba ao mudar css/
URL = "https://yucavalcante.com/bat-a11y/"
HORAS = 16
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(str(s), quote=False)
def neg(s): return re.sub(r"`(.+?)`", r"<code>\1</code>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s))).replace("R$ ", "R$\u00a0")
def rico(s):
    sai, lista = [], []
    for l in s.split("\n") + [""]:
        if l.startswith("- "): lista.append(f"<li>{neg(l[2:])}</li>"); continue
        if lista: sai.append("<ul>" + "".join(lista) + "</ul>"); lista = []
        if l.strip(): sai.append(f"<p>{neg(l)}</p>")
    return "".join(sai)
def duas(tag, pt, en, cls="", f=neg):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="pt">{f(pt)}</{tag}><{tag}{c} data-l="en" lang="en" hidden>{f(en)}</{tag}>'
def d(tag, o, cls="", f=neg):
    if isinstance(o, str): return f"<{tag}>{f(o)}</{tag}>"
    return duas(tag, o["pt"], o["en"], cls, f)
vai = lambda pt, en: f'<span data-l="pt">{neg(pt)}</span><span data-l="en" lang="en" hidden>{neg(en)}</span>'
QUEM = {"bat": ("Bat", "Bat"), "iris": ("Íris", "Íris"), "caio": ("Caio", "Caio"), "mel": ("Mel", "Mel"), "lume": ("Lume", "Lume")}
ATO = [(a["nome"]["pt"], a["nome"]["en"], a["frase"]["pt"], a["frase"]["en"]) for a in C["atos"]]
img = lambda r, nome, w, h, cls="", extra=' loading="lazy"': f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{r}img/{nome}" alt="" width="{w}" height="{h}"{extra}>'
PROV = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}

def cabeca(r, cam, titulo, desc, ld, tipo="website", jogo=False):
    assert len(titulo) <= 60 and len(desc) <= 155, (titulo, len(titulo), len(desc))
    u = URL + cam
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#22324f">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="pt-BR" href="{u}">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="{r}fontes/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}fontes/atkinson-hyperlegible-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/base.css?v={V}">
<link rel="stylesheet" href="{r}css/{"jogo" if jogo else "paginas"}.css?v={V}">
{"".join(f'<link rel="preload" href="img/{i}.webp" as="image">' for i in ("logo", "gruta", "bat")) if jogo else ""}{f'<link rel="modulepreload" href="{r}js/jogo/app.js">' if jogo else f'<script src="{r}js/pagina.js" type="module"></script>'}
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
'''
def topo(r):
    return f'''<body>
<a class="pular" href="#conteudo">{vai("Pular para o conteúdo", "Skip to content")}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Code Fauna"><span aria-hidden="true">‹</span><span class="vt">Code Fauna</span></a>
  <a class="marca" href="{r}">Bat.a11y</a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="pt" aria-pressed="true" aria-label="PT, português">PT</button><button type="button" data-lang="en" aria-pressed="false" aria-label="EN, English">EN</button></div>
</div></header>
<main id="conteudo" tabindex="-1">
'''
def pe(r):
    return f'''</main>
<footer class="rodape">
  <p>{vai("Bat.a11y faz parte da Code Fauna: jogos educacionais gratuitos e de código aberto, por Yury Cavalcante.", "Bat.a11y is part of Code Fauna: free, open source educational games by Yury Cavalcante.")}</p>
  <p class="links"><a href="{r}">{vai("Jogar", "Play")}</a><a href="{r}ementa/">{vai("Ementa", "Syllabus")}</a><a href="{r}aulas/">{vai("Aulas para ler", "Lessons to read")}</a><a href="/code-fauna/">{vai("Todos os jogos", "All games")}</a><a href="https://github.com/YUCAVALCANTE/bat-a11y">GitHub</a><a href="/code-fauna/privacidade/">{vai("Privacidade", "Privacy")}</a><a href="/code-fauna/termos/">{vai("Termos", "Terms")}</a></p>
</footer>
</body>
</html>
'''
TITULO_CURSO = "Curso de acessibilidade digital"
def curso(u):
    return {"@context": "https://schema.org", "@type": "Course", "name": f"Bat.a11y · {TITULO_CURSO}", "url": u, "image": URL + "img/og.jpg",
      "description": "Acessibilidade digital na prática: HTML semântico, contraste e ampliação, teclado e foco, texto alternativo, formulários, legendas e audiodescrição, ARIA, linguagem clara, avaliação com WCAG-EM e axe, WCAG 2.2, ABNT NBR 17225 e LBI.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "educationalLevel": "Iniciante a intermediário", "coursePrerequisites": "HTML básico. Quem não programa pode responder sem escrever código.",
      "teaches": ["acessibilidade digital", "WCAG 2.2", "ABNT NBR 17225", "HTML semântico", "contraste de cores", "navegação por teclado", "foco visível", "texto alternativo", "formulários acessíveis", "legendas e audiodescrição", "WAI-ARIA", "linguagem clara", "WCAG-EM", "axe-core", "Lei Brasileira de Inclusão"],
      "provider": PROV, "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS}H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {S[m['numero'] - 1]['nome_pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
NM, NQ = len(C["mundos"]), len(C["ordem"])
saida = {}
# ---------- o jogo
lista = "\n".join(f'      <li><a href="aulas/{m["numero"]:02d}/">{e(S[m["numero"] - 1]["nome_pt"])}: {e(m["tema"]["pt"])}</a> ' + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
saida["index.html"] = cabeca("", "", "Curso de acessibilidade digital grátis · Bat.a11y", "Conserte páginas de verdade com teclado, leitor de tela e zoom. WCAG 2.2, ARIA e NBR 17225 num jogo gratuito, em português e inglês.", curso(URL), jogo=True) + f'''<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Bat.a11y: curso gratuito de acessibilidade digital</h1>
    <p>Acessibilidade digital é fazer sites e aplicativos que todo mundo consegue usar. Na Gruta do Eco, você percorre cada página de quatro jeitos (como ela aparece, só com o teclado, na ordem da leitura e com a tela em 400%), acha o que impede alguém de terminar a tarefa e conserta o HTML e o CSS. São {NM} mundos, {NQ} missões, um projeto final e certificado gratuito, em português e inglês, sem instalar nada.</p>
    <p>Acendendo a gruta…</p>
    <ol>
{lista}
    </ol>
    <p><a href="ementa/">Ver a ementa completa</a></p>
  </div>
</main>
<noscript><p class="carregando">O jogo precisa de JavaScript. As <a href="aulas/">aulas para ler</a> funcionam sem ele.</p></noscript>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
# ---------- a ementa: as doze salas
def trecho(m):
    n = m["numero"]; w = S[n - 1]
    itens = "".join(f"<li>{d('span', C['missoes'][i]['titulo'])}</li>" for i in m["missoes"])
    return f'''<li class="trecho-em" id="mundo-{n}">
  <div class="te-arte">{img("../", f"cena-{n:02d}-pronto.webp", 620, 420)}</div>
  <article><h3>{vai(f"{n:02d}. " + w["nome_pt"], f"{n:02d}. " + w["nome"])}</h3>
    {duas("p", m["tema"]["pt"], m["tema"]["en"], "te-tema")}
    <ul class="te-missoes">{itens}</ul>
    <p class="te-sabe"><b>{vai("Você sai sabendo", "You'll be able to")}</b> {d("span", m["sabe"])}</p>
    <a class="te-aula" href="../aulas/{n:02d}/">{vai(f"Ler a aula de {w['nome_pt']}", f"Read the {w['nome']} lesson")}</a>
  </article></li>'''
partes = ""
for a in range(1, len(ATO) + 1):
    ms = [m for m in C["mundos"] if m["ato"] == a]; x = ATO[a - 1]
    partes += f'<section class="parte" aria-labelledby="parte-{a}"><h2 id="parte-{a}">{vai(f"Parte {a} · {x[0]}", f"Part {a} · {x[1]}")}</h2>{duas("p", x[2], x[3], "parte-frase")}<ol start="{ms[0]["numero"]}">{"".join(trecho(m) for m in ms)}</ol></section>'
gente = [("bat", 520, 460, "Bat", "Bat", "Uma morcega que come frutas e se guia pelo eco. Não quer elogio por abrir porta: pergunta se dá para terminar a tarefa, ou só para entrar.", "A bat who eats fruit and finds her way by echo. She wants no praise for opening a door: she asks if you can finish the task, or only get in."),
 ("iris", 360, 440, "Íris", "Íris", "Coruja cega e programadora. Ouve o leitor de tela numa velocidade que ninguém acompanha e explica como navega.", "A blind owl and a programmer. She listens to her screen reader at a speed no one can follow, and explains how she moves around."),
 ("caio", 460, 340, "Caio", "Caio", "O jabuti tem tremor nas patas e usa teclado e voz. Compra muito pela internet e reclama muito do frete.", "The tortoise has a tremor in his paws and uses keyboard and voice. He shops online a lot and complains about shipping a lot."),
 ("mel", 420, 320, "Mel", "Mel", "Preá com dislexia e TDAH. Coordena a equipe, organiza tudo em fichas e corta frase comprida.", "A cavy with dyslexia and ADHD. She runs the team, sorts everything on cards and cuts long sentences."),
 ("lume", 400, 340, "Lume", "Lume", "A mariposa que desenha as fachadas. Aprendeu a gostar de contraste depois de ver o próprio texto sumir no sol.", "The moth who designs the façades. She learned to love contrast after watching her own text vanish in the sun.")]
cast = "".join(f'<li>{img("../", f"{g[0]}.webp", g[1], g[2])}<div><h3>{vai(g[3], g[4])}</h3>{duas("p", g[5], g[6])}</div></li>' for g in gente)
perg = [("Preciso saber programar?", "Do I need to know how to code?", "HTML básico ajuda. Se ainda não tem, comece pelo Silk.web, também gratuito. Quem trabalha com design, conteúdo, testes ou produto pode marcar “Responder sem código” e escolher as mudanças em vez de escrevê-las.", "Basic HTML helps. If you're not there yet, start with Silk.web, also free. If you work in design, content, testing or product, you can pick “Answer without code” and choose the changes instead of writing them."),
 ("As páginas são de verdade?", "Are the pages real?", "São HTML e CSS de verdade, abertos dentro do jogo numa moldura isolada. O que você muda no código aparece na hora, e a conferência testa foco, nome, contraste, zoom e a tarefa inteira.", "They are real HTML and CSS, opened inside the game in an isolated frame. What you change in the code shows at once, and the check tests focus, names, contrast, zoom and the whole task."),
 ("O jogo usa um leitor de tela?", "Does the game use a screen reader?", "Não. A passagem de leitura calcula o que um leitor de tela encontra, na ordem. É uma aproximação para aprender: NVDA, JAWS, VoiceOver e TalkBack falam cada um do seu jeito, e o jogo mostra como começar com um de verdade.", "No. The reading passage works out what a screen reader finds, in order. It's an approximation for learning: NVDA, JAWS, VoiceOver and TalkBack each speak their own way, and the game shows how to start with a real one."),
 ("Quem termina sabe certificar um site?", "Will I be able to certify a website?", "Não, e o curso explica por quê. Você sai sabendo achar barreiras, consertar as mais comuns, escrever um relatório honesto e pedir teste a quem usa tecnologia assistiva todo dia.", "No, and the course explains why. You'll be able to find barriers, fix the common ones, write an honest report and ask for testing by people who use assistive technology every day."),
 ("Pessoas com deficiência testaram o jogo?", "Did people with disabilities test the game?", "Ainda não, e por isso o jogo não diz que foi testado. Os personagens mostram um jeito de usar, e cada pessoa tem o seu. Se você encontrar uma barreira aqui, [conte para nós](https://github.com/YUCAVALCANTE/bat-a11y/issues).", "Not yet, so the game doesn't claim it was. The characters show one way of using things, and each person has their own. If you run into a barrier here, [tell us](https://github.com/YUCAVALCANTE/bat-a11y/issues)."),
 ("Tem certificado?", "Is there a certificate?", f"Tem, gratuito, de {HORAS} horas, depois das {NQ} missões e do projeto final. Com a sua conta, ele ganha um código de verificação.", f"Yes, a free {HORAS}-hour one, after the {NQ} missions and the final project. With your account it gets a verification code.")]
bruto = lambda s: re.sub(r"\[(.+?)\]\((https://[^)]+)\)", r'<a href="\2">\1</a>', e(s))
LINHAS = [("a", '`<button><img src="lupa.svg"></button>`', '`<button><img src="search.svg"></button>`', "Sem texto alternativo, o botão fica sem nome. Há leitor de tela que tenta ajudar e lê o nome do arquivo: “lupa ponto svg, botão”.", "With no alternative text, the button has no name. Some screen readers try to help and read the file name: “search dot svg, button”."),
 ("b", '`<button><img src="lupa.svg" alt="Lupa"></button>`', '`<button><img src="search.svg" alt="Magnifying glass"></button>`', "Nome ele tem, mas é o nome do desenho. Quem escuta ouve “Lupa, botão” e precisa adivinhar: busca ou aumenta a letra?", "It has a name, but it's the name of the drawing. The listener hears “Magnifying glass, button” and has to guess: does it search, or zoom in?"),
 ("c", '`<button><img src="lupa.svg" alt="Buscar"></button>`', '`<button><img src="search.svg" alt="Search"></button>`', "Este! “Buscar, botão.” Num botão, o texto da imagem conta o que ele faz, e não como o desenho é.", "This one! “Search, button.” In a button, the image text says what it does, not what the drawing looks like.")]
linhas = "".join(f'<label><input type="radio" name="linha" value="{v}">{vai(p, i)}</label>' for v, p, i, _, _ in LINHAS)
porques = "".join(f'<p data-porque="{v}" data-l="pt" hidden>{neg(p)}</p><p data-porque="{v}" data-l="en" lang="en" hidden>{neg(i)}</p>' for v, _, _, p, i in LINHAS)
saida["ementa/index.html"] = cabeca("../", "ementa/", "Ementa: acessibilidade digital · Bat.a11y", "Os 12 mundos do Bat.a11y: semântica, contraste, teclado, texto alternativo, formulários, mídia, ARIA, avaliação, WCAG 2.2 e NBR 17225.", curso(URL + "ementa/")) + topo("../") + f'''<section class="capa">
  <div class="capa-tx">
    <h1>{img("../", "logo.webp", 1200, 300, "capa-logo", "")}<span class="visualmente-oculto">Bat.a11y: </span><span class="capa-h1">{vai("Acessibilidade digital, com páginas de verdade", "Digital accessibility, with real pages")}</span></h1>
    {duas("p", "Escute. Sinta. Abra o caminho.", "Listen. Feel. Open the way.", "slogan")}
    {duas("p", "A11y é accessibility: a letra a, onze letras e a letra y. Em 12 mundos, você percorre compras, matrículas e aulas de quatro jeitos, acha o que deixa alguém do lado de fora e conserta.", "A11y is accessibility: the letter a, eleven letters and the letter y. Across 12 worlds, you go through purchases, enrolments and lessons four ways, find what leaves someone outside, and fix it.", "lead")}
    <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn" href="#rolo">{vai("Ver os 12 mundos", "See the 12 worlds")}</a></p>
    <ul class="fatos"><li><b>{NQ}</b> {vai("missões", "missions")}</li><li><b>{HORAS} h</b> {vai("de curso", "of course")}</li><li><b>PT · EN</b> {vai("nos dois idiomas", "in both languages")}</li><li><b>R$ 0</b> {vai("com certificado", "certificate included")}</li></ul>
  </div>
  <div class="entrada-bat">{img("../", "bat-feliz.webp", 520, 460, "na-gruta", "")}</div>
</section>
<section class="papel prova" aria-labelledby="prova-t">
  <h2 id="prova-t">{vai("Experimente: qual destes botões diz o que faz?", "Try it: which of these buttons says what it does?")}</h2>
  {duas("p", "Os três mostram o mesmo desenho de lupa. Para quem usa leitor de tela, são três botões diferentes.", "All three show the same magnifying glass. To someone using a screen reader, they are three different buttons.")}
  <div data-prova><fieldset class="linhas"><legend class="visualmente-oculto">{vai("Escolha o botão", "Choose the button")}</legend>{linhas}</fieldset><div class="porques" aria-live="polite">{duas("p", "Escolha um deles para ouvir a diferença.", "Pick one to hear the difference.", "toque")}{porques}</div></div>
</section>
<section class="papel passagens" aria-labelledby="pas-t"><h2 id="pas-t">{vai("A mesma página, de quatro jeitos", "The same page, four ways")}</h2><dl>{"".join(f"<div><dt>{vai(a, b)}</dt><dd>{vai(c, d_)}</dd></div>" for a, b, c, d_ in (("Visual", "Visual", "Como ela aparece: cor, contraste, hierarquia e movimento.", "How it looks: colour, contrast, hierarchy and motion."), ("Teclado", "Keyboard", "Só com Tab, Enter, Espaço e Esc. Dá para ver onde o foco está?", "Only Tab, Enter, Space and Esc. Can you see where focus is?"), ("Leitura", "Reading", "Nome, papel e estado, na ordem em que um leitor de tela encontra.", "Name, role and state, in the order a screen reader finds them."), ("Ampliada", "Zoomed in", "Com zoom de 400%. O que foi cortado, e o que cobre o quê?", "At 400% zoom. What got cut, and what covers what?")))}</dl></section>
<div id="rolo" class="rolo">{partes}</div>
<section class="papel projeto-em"><div>
  <p class="kicker">{vai("Projeto final", "Final project")}</p><h2>{d("span", C["projeto"]["titulo"]) if C.get("projeto") else ""}</h2>
  {duas("p", "Um serviço inteiro, três tarefas que ninguém pode perder e nenhuma dica. Você percorre, acha as barreiras, conserta, lida com um componente de terceiros no meio do caminho e escreve o relatório, com o que ficou sem testar.", "A whole service, three tasks no one can miss, and no hints. You go through it, find the barriers, fix them, deal with a third-party component halfway and write the report, including what wasn't tested.")}
  {duas("p", "Com **75 pontos** e os passos essenciais certos, o certificado é seu.", "With **75 points** and the essential steps right, the certificate is yours.")}</div>
  {img("../", "projeto.webp", 440, 300)}
</section>
<section class="turma" aria-labelledby="turma-t"><h2 id="turma-t">{vai("Quem vive na Gruta do Eco", "Who lives in Echo Cave")}</h2><ul>{cast}</ul></section>
<section class="papel perguntas"><h2>{vai("Perguntas antes de começar", "Questions before you start")}</h2>{"".join(f"<details><summary>{vai(q[0], q[1])}</summary>{duas('p', q[2], q[3], f=bruto)}</details>" for q in perg)}
  <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar pelo mundo 1", "Start with world 1")}</a></p></section>
''' + pe("../")

# ---------- aulas para ler
def pergunta(x):
    """A pergunta de revisão da missão, com as três respostas e a explicação fechada."""
    q = x["revisao"][0]
    return f'''<div class="aula-pergunta"><p class="ap-q">{d("span", q["enunciado"])}</p><ol type="A">{"".join(f"<li>{d('span', o['texto'])}</li>" for o in q["opcoes"])}</ol><details><summary>{vai("Pense antes de abrir a resposta", "Think before opening the answer")}</summary>{"".join(f"<p><strong>{'ABC'[k]}.</strong> {d('span', o['texto'])}</p>" for k, o in enumerate(q["opcoes"]) if o.get("certa"))}{d("div", q["explica"], "", rico)}</details></div>'''
def aula(m):
    n = m["numero"]; w = S[n - 1]; nome = w["nome_pt"]; corpo = ""
    for k, i in enumerate(m["missoes"], 1):
        x = C["missoes"][i]; q = x["quem"]
        termos = "".join(f'<dt>{d("span", t["t"])}</dt><dd>{d("span", t["d"])}</dd>' for t in x["termos"])
        corpo += f'''<section class="papel aula-parte" id="{i}">
  <p class="kicker">{vai(f"Parte {k} de {len(m['missoes'])}", f"Part {k} of {len(m['missoes'])}")}</p><h2>{d("span", x["titulo"])}</h2>
  <div class="fala"><img class="fala-ret" src="../../img/retrato-{q}.webp" alt="" width="200" height="200" loading="lazy"><div class="fala-papel"><p class="fala-quem">{vai(*QUEM[q])}</p>{d("div", x["abertura"], "", rico)}</div></div>
  {d("div", x["ideia"], "aula-ideia", rico)}
  {pergunta(x)}
  <div class="aula-termos"><h3>{vai("Palavras novas", "New words")}</h3><dl>{termos}</dl></div>
  <p class="aula-regra"><b>{vai("Para o caderno", "For the notebook")}</b> {d("span", x["regra"])}</p>
  <p><a class="btn vazado mini" href="../../#/missao/{i}">{vai("Praticar no jogo", "Practise in the game")}</a></p>
</section>'''
    ant = f'<a class="btn vazado" href="../{n-1:02d}/">{vai("‹ " + S[n-2]["nome_pt"], "‹ " + S[n-2]["nome"])}</a>' if n > 1 else ""
    prox = f'<a class="btn tinta" href="../{n+1:02d}/">{vai(S[n]["nome_pt"] + " ›", S[n]["nome"] + " ›")}</a>' if n < NM else f'<a class="btn tinta" href="../../">{vai("Começar a jogar", "Start playing")}</a>'
    u = f"aulas/{n:02d}/"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f"{nome}: {m['tema']['pt']}", "url": URL + u, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "learningResourceType": "Aula", "teaches": m["tema"]["pt"], "image": URL + "img/og.jpg",
          "isPartOf": {"@type": "Course", "name": f"Bat.a11y · {TITULO_CURSO}", "url": URL, "description": "Curso gratuito de acessibilidade digital.", "provider": PROV}, "provider": PROV}
    tit = f"{nome} · {m['tema']['pt'].rstrip('.')} · Bat.a11y"
    if len(tit) > 60: tit = f"{nome} · Acessibilidade · Bat.a11y"
    desc = f"Aula grátis, {n} de 12: acessibilidade digital. " + w["missao"]["pt"].replace("**", "")
    saida[u + "index.html"] = cabeca("../../", u, tit, desc[:155], ld, "article") + topo("../../") + f'''<div class="pagina larga">
  <a class="voltar" href="../">{vai("‹ Todas as aulas", "‹ All lessons")}</a>
  <header class="aula-capa papel"><div><p class="kicker">{vai(f"Aula {n} de {NM}", f"Lesson {n} of {NM}")}</p><h1>{vai(nome, w["nome"])}</h1>{duas("p", m["tema"]["pt"], m["tema"]["en"], "lead")}{d("p", w["missao"])}</div>{img("../../", f"cena-{n:02d}-pronto.webp", 620, 420, "", "")}</header>
{corpo}
  <p class="acoes aula-nav">{ant}{prox}</p>
</div>''' + pe("../../")
for m in C["mundos"]: aula(m)
indice = "".join(f'<li><a href="{m["numero"]:02d}/">{img("../", f"cena-{m['numero']:02d}-pronto.webp", 620, 420)}<b>{m["numero"]}. {vai(S[m["numero"]-1]["nome_pt"], S[m["numero"]-1]["nome"])}</b>{duas("small", m["tema"]["pt"], m["tema"]["en"])}</a></li>' for m in C["mundos"])
saida["aulas/index.html"] = cabeca("../", "aulas/", "Aulas de acessibilidade para ler · Bat.a11y", "As 12 aulas do Bat.a11y em texto: semântica, contraste, teclado, texto alternativo, formulários, mídia, ARIA, avaliação e normas.",
    {"@context": "https://schema.org", "@type": "ItemList", "name": "Aulas do Bat.a11y", "itemListElement": [{"@type": "ListItem", "position": m["numero"], "name": S[m["numero"]-1]["nome_pt"], "url": f"{URL}aulas/{m['numero']:02d}/"} for m in C["mundos"]]}) + topo("../") + f'''<div class="pagina larga"><header class="papel"><h1>{vai("As aulas em texto", "The lessons as text")}</h1>{duas("p", "As mesmas lições do jogo, para ler com calma ou imprimir. A prática, com as páginas para percorrer e consertar, fica no jogo.", "The same lessons as the game, to read at your own pace or print. The practice, with pages to go through and fix, is in the game.", "lead")}<p class="acoes"><a class="btn tinta" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="../ementa/">{vai("Ver a ementa", "See the syllabus")}</a></p></header>
<ol class="indice">{indice}</ol></div>''' + pe("../")
# ---------- 404 (caminhos absolutos: ela aparece em qualquer endereço)
B = "/bat-a11y/"
saida["404.html"] = cabeca(B, "404.html", "Página não encontrada · Bat.a11y", "Esta página não existe.", {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}).replace('<link rel="canonical" href="' + URL + '404.html">', '<meta name="robots" content="noindex">') + topo(B) + f'''<div class="pagina"><section class="papel perdida">{img(B, "bat-preocupa.webp", 520, 460, "", "")}<div><p class="kicker">404</p><h1>{vai("Esta porta não existe", "This door doesn't exist")}</h1>{duas("p", "O endereço pode ter um erro de digitação. O caminho de volta está logo aqui.", "There may be a typo in the address. The way back is right here.")}<p class="acoes"><a class="btn tinta" href="{B}">{vai("Voltar à gruta", "Back to the cave")}</a><a class="btn vazado" href="{B}aulas/">{vai("Ver as aulas", "See the lessons")}</a></p></div></section></div>''' + pe(B)

errado = []
for cam, txt in saida.items():
    f = RAIZ / cam
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: errado.append(cam)
    else:
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt, encoding="utf-8")
if errado: sys.exit("fora de dia (rode python3 ferramentas/gerar_paginas.py): " + ", ".join(errado))
print(f"{len(saida)} páginas " + ("em dia" if "--conferir" in sys.argv else "geradas"))
