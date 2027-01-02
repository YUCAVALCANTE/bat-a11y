"""Bichos soltos, retratos, selos, mesa, letreiro e ícones do Bat.a11y. Uso: python3 pecas.py [bichos|retratos|selos|mesa|logo|icones|figuras|livre ...]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from bichos import *
IMG = Path(__file__).resolve().parents[2]/'img'
CREME, AZUL, ROSA, VERDE = '#f4e6b8', '#cdd8e8', '#eec3a8', '#c9d3b0'
class Em:
    """Desenha numa folha já aberta, deslocado e em outra escala."""
    def __init__(s, R, x, y, e=1, r=0): s.R, s.x, s.y, s.e, s.r = R, x, y, e, r
    def camada(s, m, cor, alt=5, **k): s.R.camada(g(m, s.x, s.y, s.e, s.r), cor, alt*min(1.6, max(.6, s.e)), **k); return s
    def tinta(s, m): s.R.tinta(g(m, s.x, s.y, s.e, s.r)); return s
    def seco(s, m, f=1., larg=1.6, dentro=None): s.R.seco(g(m, s.x, s.y, s.e, s.r), f, larg, dentro and g(dentro, s.x, s.y, s.e, s.r)); return s
def salva(R, nome, q=86, tam=None, alfa=True):
    c, a = R.fim(); return grava(c, str(IMG/nome), a if alfa else None, q, tam)
def solto(nome, w, h, f, esc=2, tam=None): R = Relevo(w, h, '#7b4a36', esc, alfa=True, seed=len(nome)); f(R); salva(R, nome, tam=tam or (w, h))

def bichos():
    for c, n in (('normal', 'bat'), ('pisca', 'bat-pisca'), ('feliz', 'bat-feliz'), ('preocupa', 'bat-preocupa')): solto(f'{n}.webp', 520, 460, lambda R: morcega(R, 260, 250, .9, c), 2, (1040, 920))
    solto('iris.webp', 360, 440, lambda R: suindara(R, 180, 392, 1.06), 2, (720, 880)); solto('caio.webp', 460, 340, lambda R: jabuti(R, 222, 322, 1.14), 2, (920, 680))
    solto('mel.webp', 420, 320, lambda R: prea(R, 190, 306, 1.2), 2, (840, 640)); solto('lume.webp', 400, 340, lambda R: mariposa(R, 200, 160, 1.02), 2, (800, 680))

def moldura(R, cor, n=0):
    """Um disco irregular de papel, com a borda em camadas: o fundo dos retratos."""
    o = lambda r, s_: F([(100+math.cos(a)*(r+math.sin(a*3+s_)*3), 100+math.sin(a)*(r+math.cos(a*2+s_)*3)) for a in np.linspace(0, 2*math.pi, 13)[:-1]], '#000'); R.camada(o(95, n), NOITE2, 4); R.camada(o(88, n+1), cor, 3); return o(88, n+1)
def retratos():
    def faz(nome, cor, f, n):
        R = Relevo(200, 200, NOITE, 2, alfa=True, seed=n); moldura(R, cor, n); base = R.A.copy(); B = Relevo(200, 200, '#7b4a36', 2, alfa=True, seed=n+9); f(B)
        c, a = B.fim(); yy, xx = np.mgrid[0:400, 0:400]; den = np.clip((93*2-np.hypot(xx-200, yy-200))+.5, 0, 1); a = a*den; sb = nd.shift(nd.gaussian_filter(a, 7), (8, 5)); R.c *= (1-.34*sb*(1-a)*(base > .5))[..., None]; R.c = mistura(R.c, c, a); R.A = np.maximum(base, a); salva(R, f'retrato-{nome}.webp')
    for c, s_ in (('normal', ''), ('feliz', '-feliz'), ('preocupa', '-preocupa')): faz(f'bat{s_}', CREME, lambda R, c=c: morcega(R, 100, 176, .9, c), 1)
    faz('iris', ROSA, lambda R: suindara(R, 100, 300, .78), 2); faz('caio', VERDE, lambda R: jabuti(R, -215, 400, 1.75), 3); faz('mel', AZUL, lambda R: prea(R, -4, 232, .92), 4); faz('lume', CREME, lambda R: mariposa(R, 100, 104, .5), 5)

SELOS = [('primeira', 12, TER2), ('ato-1', 1, CREME), ('ato-2', 4, AZUL), ('ato-3', 7, ROSA), ('ato-4', 11, VERDE), ('cacador', 10, AMA), ('provas', 5, AZUL), ('transferir', 2, VERDE), ('calibrado', 3, ROSA), ('revisao', 9, AZUL), ('sequencia', 8, CREME)]
def disco(R, cor, aro, n=12, am=.05):
    P = [((74+(5 if i % 2 else 0))*math.cos(i*math.pi/n), (74+(5 if i % 2 else 0))*math.sin(i*math.pi/n)) for i in range(2*n)]
    R.camada(F(P, '#000'), aro, 4); R.camada(el(0, 0, 64), cor, 3); R.seco(anel(0, 0, 57, '#000', 2.4), 1)
def selos():
    for n_, i, cor in SELOS: R = Relevo(160, 160, TER, 2, vb=(-84, -84, 168, 168), alfa=True, seed=i); disco(R, cor, [TER, NOITE2, MUSGO][i % 3]); ic(R, i); salva(R, f'selos/{n_}.webp')
    R = Relevo(160, 160, TER, 2, vb=(-84, -84, 168, 168), alfa=True, seed=44); disco(R, CREME, TER); porta(Em(R, 0, 44, .48), 'aberta', 'arco', TER); salva(R, 'selos/projeto.webp')
    R = Relevo(160, 160, TER, 2, vb=(-84, -84, 168, 168), alfa=True, seed=45); disco(R, ROSA, NOITE2); morcega(R, 0, 6, .2); salva(R, 'selos/oficina.webp')
def mesa():
    """Os seis atalhos: peças soltas de papel."""
    def faz(nome, f): R = Relevo(160, 160, CRU_, 2, vb=(-80, -80, 160, 160), alfa=True, seed=len(nome)); f(R); salva(R, f'mesa/{nome}.webp')
    Z = lambda L, n_=2: F([p+(1,) for p in L], '#000', n=n_)
    def oficina(R):
        R.camada(Z([(-64,-50),(64,-50),(64,46),(-64,46)]), NOITE, 6); R.camada(Z([(-56,-34),(56,-34),(56,38),(-56,38)]), '#fffaf0', 2); R.tinta(Lx([(-40,-18),(-50,-6),(-40,6)], TINTA, 6)+Lx([(-8,-18),(2,-6),(-8,6)], TINTA, 6)+Lx([(-20,10),(-28,-22)], TINTA, 5)); R.camada(Z([(-44,18),(6,18),(6,30),(-44,30)]), TER2, 2); R.camada(g(Z([(-8,-44),(8,-44),(8,34),(0,50),(-8,34)]), 44, 8, 1, 28), AMA, 6); R.camada(g(Z([(-8,34),(8,34),(0,50)]), 44, 8, 1, 28), TINTA, 1)
    def revisao(R):
        for i, k in enumerate((TER2, '#8fa57a', '#fffaf0')): R.camada(g(Z([(-42,-54),(42,-54),(42,54),(-42,54)]), -12+i*12, 0, 1, -14+i*13), k, 5)
        R.tinta(g(Lx([(-22,-8),(-6,12),(24,-26)], TINTA, 8), 12, 0, 1, 12))
    def diario(R): R.camada(Z([(-50,-62),(50,-62),(50,62),(-50,62)]), TER, 6); R.camada(Z([(-38,-54),(44,-54),(44,54),(-38,54)]), '#fffaf0', 2); R.camada(Z([(-50,-62),(-32,-62),(-32,62),(-50,62)]), '#8f3f25', 3); R.camada(Z([(20,-62),(32,-62),(32,-22),(26,-30),(20,-22)]), NOITE, 3); R.tinta(''.join(Lx([(-20,-26+i*18),(34-(i % 2)*16 if i else 8,-26+i*18)], TINTA, 4.5) for i in range(5)))
    def conquistas(R): R.camada(Z([(-26,4),(-4,14),(-18,68),(-28,54),(-44,58)]), NOITE2, 4); R.camada(Z([(26,4),(4,14),(18,68),(28,54),(44,58)]), NOITE, 4); R.camada(g(F([((58 if i % 2 else 50)*math.cos(i*math.pi/10), (58 if i % 2 else 50)*math.sin(i*math.pi/10)) for i in range(20)], '#000'), 0, -16), AMA, 6); R.camada(el(0,-16,38), '#fffaf0', 2); R.tinta(Lx([(-16,-16),(-4,-4),(18,-30)], TINTA, 8))
    def diagnostico(R): R.camada(Z([(-54,-20),(54,-20),(40,-60),(-40,-60)]), TER2, 5); E = Em(R, 0, 54, .62); porta(E, 'encostada', 'arco', NOITE2)
    def certificado(R): R.camada(Z([(-66,-46),(66,-46),(66,46),(-66,46)]), '#fffaf0', 6); R.seco(f'<rect x="-57" y="-37" width="114" height="74" fill="none" stroke="#000" stroke-width="3"/>', 1); R.tinta(Lx([(-38,-16),(20,-16)], TINTA, 6)+Lx([(-38,2),(4,2)], TINTA, 4)+Lx([(-38,16),(-6,16)], TINTA, 4)); R.camada(F([((22 if i % 2 else 18)*math.cos(i*math.pi/8)+36, (22 if i % 2 else 18)*math.sin(i*math.pi/8)+16) for i in range(16)], '#000'), TER, 5); R.camada(el(36,16,10), AMA, 2)
    for f in (oficina, revisao, diario, conquistas, diagnostico, certificado): faz(f.__name__, f)

ESC = {'vertical': lambda w, h: ''.join(f'<path d="M{x} -12V{-h+34}" stroke="#000" stroke-width="5" stroke-linecap="round" fill="none"/>' for x in np.linspace(-w/2+18, w/2-18, 4))}
def contorno(forma, w, h):
    if forma == 'redonda': r = h/2; return f'<circle cx="0" cy="{-r}" r="{r}"/>'
    if forma == 'reta': return f'<path d="M{-w/2} 0V{-h}H{w/2}V0Z"/>'
    if forma == 'ogiva': return f'<path d="M{-w/2} 0V{-h*.55}Q{-w/2} {-h*.86} 0 {-h}Q{w/2} {-h*.86} {w/2} {-h*.55}V0Z"/>'
    return f'<path d="M{-w/2} 0V{-h+w/2}A{w/2} {w/2} 0 0 1 {w/2} {-h+w/2}V0Z"/>'
def porta(R, estado, forma='arco', cor=TER, w=120, h=200, batente='#b98a5c', luz='#fff6d2', desenho='vertical'):
    """Porta de papel. Base no chão (0,0). fechada, encostada ou aberta."""
    if forma == 'redonda': w = h = 176
    R.camada(g(contorno(forma, w, h), 0, 0, 1.0, 0, 1.0) if forma == 'redonda' and False else contorno(forma, w+26, h+(13 if forma != 'redonda' else 26)) if forma != 'redonda' else f'<circle cx="0" cy="{-h/2}" r="{h/2+13}"/>', batente, 4)
    dentro = contorno(forma, w, h)
    if estado == 'fechada': folha, esc = dentro, 1
    R.camada(dentro, luz if estado != 'fechada' else '#2b2a30', .5, borda=.4)
    def folha_(ex, x0, tom): # a folha da porta gira na dobradiça da direita: fica mais estreita e ganha altura de um lado
        m = g(dentro, x0, 0, 1, 0, ex); R.camada(m, cor, 5 if estado != 'fechada' else 2.5, tom=tom)
        if desenho == 'vertical': R.seco(g(ESC['vertical'](w, h), x0, 0, 1, 0, ex), -1, 2)
        elif desenho == 'quadros': R.seco(g(''.join(f'<rect x="{a}" y="{-h*.72+b}" width="{w*.3}" height="{h*.24}" rx="4" fill="none" stroke="#000" stroke-width="4"/>' for a in (-w*.38, w*.08) for b in (0, h*.32)), x0, 0, 1, 0, ex), 1, 2)
        elif desenho == 'ondas': R.seco(g(''.join(Lx([(-w/2+14+i*(w-28)/6, -h*.3-k*26+(5 if i % 2 else -5)) for i in range(7)], '#000', 4) for k in range(4)), x0, 0, 1, 0, ex), 1, 2)
        elif desenho == 'pontos': R.seco(g(''.join(el(-w*.28+i*w*.28, -h*.24-k*26, 5) for i in range(3) for k in range(4)), x0, 0, 1, 0, ex), 1, 2)
        R.camada(el(x0+(-w/2+17)*ex, -h*.42, 6.5*max(.6, ex), 6.5), AMA, 2)
    if estado == 'fechada': folha_(1, 0, None)
    elif estado == 'encostada': folha_(.80, w*.10, (0, .88, 1.05))
    else: folha_(.34, w*.5+w*.17, (0, 1.1, .8))

def letreiro(R, txt, x, y, corpo, cor, alt, fonte='700-normal'):
    from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen
    f = TTFont(str(IMG.parent/f'fontes/atkinson-hyperlegible-latin-{fonte}.woff2')); gs, cm, u = f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm; k = corpo/u; px = x; o = []
    for ch in txt: gl = cm[ord(ch)]; p = SVGPathPen(gs); gs[gl].draw(p); o.append((f'<path transform="translate({px:.1f} {y}) scale({k:.5f} {-k:.5f})" d="{p.getCommands()}"/>', ch)); px += gs[gl].width*k
    return o, px
def logo():
    R = Relevo(1200, 300, CRU_, 1.5, alfa=True, seed=5); o, fim = letreiro(R, 'Bat.a11y', 0, 0, 300, '', 4); x0 = (1200-fim)/2; o, fim = letreiro(R, 'Bat.a11y', x0, 236, 300, '', 4)
    for i, (m, ch) in enumerate(o):
        R.camada(f'<g stroke="#000" stroke-width="22" stroke-linejoin="round">{m}</g>', NOITE, 7)
    for i, (m, ch) in enumerate(o): R.camada(m, CRU_ if i < 3 else [TER2, AMA, TER2, AMA, TER2][i-3], 5)
    salva(R, 'logo.webp')

def icones():
    R = Relevo(512, 512, NOITE, 2, seed=3); 
    for r, k in ((236, NOITE2), (206, '#7389b3'), (176, TER), (150, CREME)): R.camada(el(256, 256, r, r*.98), k, 9)
    R.seco(''.join(anel(256, 262, q, '#000', 7) for q in (60, 92, 124)), 1, 3, el(256, 256, 150)); morcega(R, 256, 290, .8); c, _ = R.fim(); im = Image.fromarray((np.clip(c, 0, 1)*255).astype(np.uint8))
    for n, t in (('icone-512.png', 512), ('icone-192.png', 192), ('apple-touch-icon.png', 180)): im.resize((t, t), Image.LANCZOS).save(IMG/n)
    im.crop((200, 200, 824, 824)).resize((32, 32), Image.LANCZOS).save(IMG/'favicon-32.png')

if __name__ == '__main__':
    for n in (sys.argv[1:] or ['bichos', 'retratos', 'selos', 'mesa', 'logo', 'icones']): globals()[n](); print(n)
