"""Bat.a11y: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json.

Nas páginas (HTML, CSS e ações) o que muda de idioma vai entre [[português|inglês]]; o resto é igual nos dois."""
import re

_PAR = re.compile(r"\[\[([^|\]]*)\|([^\]]*)\]\]")
def B(s):
    """Trecho com pares [[pt|en]]. Sem par nenhum, volta como texto simples, igual nos dois idiomas."""
    if s is None or isinstance(s, dict): return s
    s = s.strip("\n")
    return {"pt": _PAR.sub(r"\1", s), "en": _PAR.sub(r"\2", s)} if _PAR.search(s) else s
def L(pt, en): return {"pt": pt, "en": en}

# ---------- contextos ----------
def codigo(arquivo, src): return {"tipo": "codigo", "arquivo": arquivo, "codigo": B(src)}
def saida(pt, en=None, titulo=None): return {"tipo": "saida", "texto": L(pt, en) if en else B(pt), **({"titulo": titulo} if titulo else {})}
def tabela(colunas, linhas, legenda=None): return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None): return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}
def figura(img, cena): return {"tipo": "figura", "img": img, "cena": cena}
def pagina(html, css="", acoes=None, comeca="visual", passagens=None, palavras=None):
    """A página de verdade, para percorrer antes de responder."""
    d = {"tipo": "pagina", "html": B(html), "css": B(css), "comeca": comeca}
    if acoes: d["acoes"] = {k: B(v) for k, v in acoes.items()}
    if passagens: d["passagens"] = passagens
    if palavras: d["palavras"] = palavras
    return d

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]
def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas."""
    certa = next(o for o in opcoes if o[1]); erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes); _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in _girar(opcoes)])
def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])
def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    ids = {c[0] for c in categorias}; assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio, categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])
def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)
def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia, rotulo=rotulo, dicaErro=dica_erro)
def cacar(enunciado, arquivo, src, alvos, explica, pistas, porques=None, contexto=None):
    """Marcar linhas do código. alvos = trechos (em português) que identificam cada linha certa."""
    c = B(src); pt, en = (c["pt"].split("\n"), c["en"].split("\n")) if isinstance(c, dict) else (c.split("\n"),) * 2
    def onde(t):
        q = [i for i, l in enumerate(pt) if t in l]; assert len(q) == 1, (t, q); return q[0]
    return _base("cacar", enunciado, explica, pistas, contexto, arquivo=arquivo, linhas=[a if a == b else L(a, b) for a, b in zip(pt, en)], alvos=sorted(onde(a) for a in alvos), porques={str(onde(k)): v for k, v in (porques or {}).items()} or None)

# ---------- a página que se conserta ----------
def troca(t, *muda, certa=True, porque=None):
    """Uma mudança pronta. muda = (de, para) no HTML ou (de, para, "css"); de vazio no CSS acrescenta no fim."""
    return {"t": t, "muda": [[B(m[0]), B(m[1]), *(m[2:])] for m in muda], "certa": certa, **({"porque": porque} if porque else {})}
def _meta(p, t, cuida, porque, **m):
    return {"p": p, "t": t, **m, **({"cuida": True} if cuida else {}), **({"porque": porque} if porque else {})}
def ve(t, cuida=False, porque=None, **m): return _meta("visual", t, cuida, porque, **m)
def tec(t, cuida=False, porque=None, **m): return _meta("teclado", t, cuida, porque, **m)
def lei(t, cuida=False, porque=None, **m): return _meta("leitura", t, cuida, porque, **m)
def amp(t, cuida=False, porque=None, **m): return _meta("ampliada", t, cuida, porque, **m)
def alvo(papel, nome=None, rot=None, em=None, rotulo=False):
    """Um elemento pelo que ele é para quem navega: papel e nome (expressão regular, com [[pt|en]])."""
    return {"papel": papel, **({"nome": B(nome)} if nome else {}), **({"rot": rot} if rot else {}), **({"em": em} if em else {}), **({"rotulo": True} if rotulo else {})}
def corrigir(enunciado, html, css, trocas, metas, explica, pistas, acoes=None, comeca="visual", palavras=None, sem_css=False, contexto=None, apoio=None):
    """A solução é o conjunto das trocas certas; quem escreve código passa pelas mesmas metas."""
    assert any(t["certa"] for t in trocas) and any(not t["certa"] for t in trocas), enunciado
    return _base("corrigir", enunciado, explica, pistas, contexto, apoio=apoio, html=B(html), css=B(css), trocas=trocas, metas=metas, comeca=comeca, palavras=palavras,
                 acoes={k: B(v) for k, v in acoes.items()} if acoes else None, semCss=True if sem_css else None)

# ---------- texto, relato, prioridade e cor ----------
def item(rot, ops, img=None, cena=None):
    """ops = [(texto, certa, porque)]"""
    assert sum(1 for o in ops if o[1]) == 1, rot
    return {"rot": rot, "ops": [{"t": t, **({"certa": True} if c else {"porque": p})} for t, c, p in _girar(ops)], **({"img": img, "cena": cena} if img else {})}
def campos(enunciado, itens, explica, pistas, contexto=None, apoio=None): return _base("campos", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)
def prova(t, tem=None, sem=None, max=None, min=None, porque=None): return {"t": t, **{k: v for k, v in dict(tem=tem, sem=sem, max=max, min=min, porque=porque).items() if v is not None}}
def escrever(enunciado, quais, solucao, explica, pistas, contexto=None, apoio=None):
    """quais = [(rótulo, [prova, …])]; solucao = um texto por campo, que passa em tudo."""
    return _base("escrever", enunciado, explica, pistas, contexto, apoio=apoio, campos=[{"rot": r, "provas": p} for r, p in quais], solucao=solucao)
def orcamento(enunciado, limite, itens, explica, pistas, contexto=None, apoio=None):
    """itens = [(texto, efeito, horas, certa, porque)]"""
    assert sum(i[2] for i in itens if i[3]) <= limite, enunciado
    return _base("orcamento", enunciado, explica, pistas, contexto, apoio=apoio, limite=limite, itens=[{"t": t, "efeito": e, "h": h, "certa": c, "porque": p} for t, e, h, c, p in itens])
def cor(rot, fundo, cor, min, amostra, solucao, perto=None, longe=None, borda=False):
    return {"rot": rot, "fundo": fundo, "cor": cor, "min": min, "amostra": amostra, "solucao": solucao, **({"perto": perto, "longe": longe} if perto else {}), **({"borda": True} if borda else {})}
def contraste(enunciado, alvos, explica, pistas, contexto=None, apoio=None): return _base("contraste", enunciado, explica, pistas, contexto, apoio=apoio, alvos=alvos)

# abreviações para escrever as missões
def T(pt, en, dpt, den): return termo(L(pt, en), L(dpt, den))
def o(pt, en, porque_pt=None, porque_en=None): return (L(pt, en), porque_pt is None, L(porque_pt, porque_en) if porque_pt else None)
def dicas(a, b, c, d): return [L(a, b), L(c, d)]
def termo(t, d): return {"t": t, "d": d}
QUEM = ("bat", "iris", "caio", "mel", "lume")
def missao(id, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, desafio=False):
    assert quem in QUEM and len(etapas) == 2 and revisao and all(r["tipo"] == "escolha" for r in revisao), id
    d = {"id": id, "mundo": int(id[1:3]), "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos, "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if desafio: d["desafio"] = True
    return d

# ---------- mundos e salões (a ordem vem do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Eco", "Echo"), "frase": L("Achar a barreira, dar estrutura e deixar legível.", "Find the barrier, add structure and make it legible.")},
    {"nome": L("Passagem", "Passage"), "frase": L("Andar sem mouse, dar nome às coisas e errar sem ficar preso.", "Move without a mouse, name things and make mistakes without getting stuck.")},
    {"nome": L("Salão", "Hall"), "frase": L("Som e vídeo, peças que se mexem e cabeça cheia.", "Sound and video, moving parts and a full head.")},
    {"nome": L("Saída", "Exit"), "frase": L("Avaliar direito, impedir que volte e reabrir a gruta.", "Evaluate properly, keep it from coming back and reopen the cave.")},
]
MUNDOS = [
    (1, "Echo", L("Pessoas, barreiras e tecnologias assistivas", "People, barriers and assistive technology")),
    (2, "Folds", L("HTML semântico, títulos, regiões e ordem de leitura", "Semantic HTML, headings, regions and reading order")),
    (3, "Ink", L("Contraste, cor, espaçamento e zoom de 400%", "Contrast, colour, spacing and 400% zoom")),
    (4, "Handrail", L("Teclado, foco visível, alvos e arrastar", "Keyboard, visible focus, targets and dragging")),
    (5, "Tags", L("Texto alternativo e nome de ícones, links e gráficos", "Alt text and names for icons, links and charts")),
    (6, "Counter", L("Formulários: rótulo, erro, tempo e login", "Forms: labels, errors, time and login")),
    (7, "Echoes", L("Legenda, audiodescrição, Libras e movimento", "Captions, audio description, sign language and motion")),
    (8, "Machinery", L("ARIA: abas, menus, janelas e avisos", "ARIA: tabs, menus, dialogs and live messages")),
    (9, "Quiet", L("Linguagem clara, memória, distração e prazo", "Plain language, memory, distraction and deadlines")),
    (10, "Lantern", L("Avaliar com ferramenta, mão, leitor e gente", "Evaluating with tools, by hand, by ear and with people")),
    (11, "Keystone", L("Lei, normas, componentes, testes e compras", "Law, standards, components, tests and procurement")),
    (12, "Open Cave", L("Avaliar e consertar um serviço inteiro", "Evaluate and fix a whole service")),
]
