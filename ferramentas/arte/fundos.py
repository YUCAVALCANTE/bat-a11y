"""Os fundos de papel: a boca da gruta, os quatro salões, as bordas, a moldura das folhas, as texturas e as peças da cena livre."""
from pecas import *
from cenas import eco
from concurrent.futures import ProcessPoolExecutor
def onda(cx, cy, rx, ry, s_, am=.045, n=22, p=.8):
    r = np.random.default_rng(s_); t = np.linspace(0, 2*np.pi, n+1)[:-1]; kk = 1+r.uniform(-am, am, n)
    return dd([(cx+rx*np.sign(np.cos(u))*abs(np.cos(u))**p*q, cy+ry*np.sign(np.sin(u))*abs(np.sin(u))**p*q) for u, q in zip(t, kk)])
def gruta():
    """A entrada: folhas cada vez mais fundas, três portas e o Caio a caminho. A Bat fica de fora, porque ela se mexe na página."""
    R = Relevo(1080, 900, '#7b4a36', 1.5, alfa=True, seed=3); fora = onda(540, 450, 522, 430, 6); R.camada(f'<path d="{fora}"/>', '#f6e6b4', .5); cx, cy = 540, 360
    R.seco(''.join(anel(cx, cy-40, r, '#000', 7) for r in range(150, 700, 52)), 1.3, 2.4)
    R.camada(f'<clipPath id="k"><path d="{fora}"/></clipPath><g clip-path="url(#k)">'+F([(20,678),(190,666),(350,674),(550,664),(750,674),(1060,662),(1060,940,1),(20,940,1)], '#000')+'</g>', '#e6c98f', 6)
    for x, k, est, de in ((356, NOITE2, 'fechada', 'vertical'), (724, MUSGO, 'fechada', 'ondas'), (532, TER, 'aberta', 'vertical')): porta(Em(R, x, 680, .84 if est != 'aberta' else .92), est, 'arco', k, desenho=de)
    R.camada(F([(478,681,1),(587,681,1),(630,740),(690,830),(700,900,1),(340,900,1),(360,830),(440,740)], '#000', n=10), '#f6e6b4', .8)
    for i, (rx, ry, cor, alt) in enumerate(((388,338,'#d8a27a',7),(424,366,'#a9654d',8),(458,390,'#7b8aa6',9),(490,410,'#50658c',10))): R.camada(f'<path fill-rule="evenodd" d="{fora}{onda(540, 448, rx, ry, 20+i, .03)}"/>', cor, alt)
    for x, l, w in ((250,170,44),(332,110,32),(812,210,52),(880,150,40),(736,90,26)): R.camada(F([(x-w,30,1),(x+w,30,1),(x+w*.45,30+l*.5),(x,30+l,1),(x-w*.45,30+l*.5)], '#000'), NOITE, 8, tom=(0, 1.2, .9))
    jabuti(R, 400, 762, .36); R.A = np.minimum(R.A, Relevo(1080, 900, '#000', 1.5)._m(f'<path d="{fora}"/><rect x="200" y="28" width="720" height="120"/>')); salva(R, 'gruta.webp', 84)
CORES = [None, '#2b3d60', '#4a6490', '#9c4a31', '#8a9a68', NOITE]
def salao(k):
    R = Relevo(1600, 760, CORES[k], 1, seed=k); liso = R.c.copy()
    if k == 1: R.seco(''.join(anel(x, 880, q, '#000', 9) for x in (300, 1300) for q in range(120, 1000, 74)), .55, 3)
    if k == 2: R.seco(''.join(f'<path d="M{x} -20L{x-420} 780" stroke="#000" stroke-width="7"/>' for x in range(0, 2060, 62)), .5, 3)
    if k == 3: R.seco(''.join(Lx([(x, y+(13 if (x//50) % 2 else -13)) for x in range(-50, 1700, 50)], '#000', 8) for y in range(20, 780, 62)), .5, 3)
    if k == 4: R.seco(''.join(f'<path d="M{x} {y-15}L{x+15} {y}L{x} {y+15}L{x-15} {y}Z"/>' for j, y in enumerate(range(20, 780, 56)) for x in range(20+(j % 2)*34, 1640, 68)), .5, 3)
    yy = np.arange(760)[:, None, None]; m = np.clip(np.minimum(yy, 759-yy)/150, 0, 1)**1.3; R.c = liso*(1-m)+R.c*m; k < 5 and salva(R, f'salao-{k}.webp', 74, alfa=False)
    B = Relevo(1600, 130, CORES[k], 1, alfa=True, seed=k+10); r = np.random.default_rng(k+2)
    for j, cor in enumerate(((NOITE2, '#50658c'), ('#7b8aa6', '#62799f'), ('#d8a27a', '#b9654a'), ('#dbc68c', '#a9b886'), ('#50658c', NOITE2))[k-1]+(CORES[k],)): B.camada(F([(-20, 200, 1), (-20, 20+j*26, 1)]+[(x, 22+j*26+r.uniform(-13, 13)) for x in range(60, 1600, 130)]+[(1620, 20+j*26, 1), (1620, 200, 1)], '#000'), cor, 6)
    salva(B, f'borda-{k}.webp', 80)
def texturas():
    for n, cor in (('papel-noite', NOITE), ('papel-cru', '#efe7d6')):
        R = Relevo(600, 600, cor, 1, seed=8); c, _ = R.fim(); m = 90  # emenda invisível: a borda se mistura com o lado oposto
        for ax in (0, 1):
            c = np.moveaxis(c, ax, 0); w = np.linspace(0, 1, m)[:, None, None]; c[:m] = c[:m]*w+c[-m:]*(1-w); c = np.moveaxis(c[:-m], 0, ax)
        grava(c, str(IMG/f'{n}.webp'), None, 70)
    # moldura das folhas: três papéis recortados em volta de um papel liso; a ondulação fecha em cada lado
    R = Relevo(600, 600, NOITE, 1, alfa=True, seed=12)
    def volta(m, a, f): 
        L = 600-2*m; q = lambda t: m+a*(math.sin((m+L*t-60)/480*2*math.pi*2+f) if 0 < t < 1 else 0)
        N = 60; u = [i/N for i in range(N)]; return F([(m+L*t, q(t), 1) for t in u]+[(600-q(t), m+L*t, 1) for t in u]+[(600-m-L*t, 600-q(t), 1) for t in u]+[(q(t), 600-m-L*t, 1) for t in u], '#000', n=2)
    for m, a, f, k in ((5, 3, 0, NOITE2), (15, 3, 2, TER), (26, 3, 4, '#d8a27a'), (37, 2.4, 1, '#fdf8ec')): R.camada(volta(m, a, f), k, 4)
    c, a = R.fim(); yy, xx = np.mgrid[0:600, 0:600]; dist = np.minimum(np.minimum(xx, 599-xx), np.minimum(yy, 599-yy)); lz = np.clip((dist-44)/14, 0, 1)[..., None]; c = c*(1-lz)+hexa('#fdf8ec')*lz; grava(c, str(IMG/'moldura.webp'), a, 88)
def projeto():
    """A gruta reaberta: a maior boca de todas, com a porta aberta e gente entrando."""
    R = Relevo(760, 480, NOITE, 1.5, alfa=True, seed=21)
    for a, b, k in ((372, 232, '#50658c'), (350, 212, '#7b8aa6'), (328, 194, '#a9654d'), (306, 176, '#d8a27a'), (284, 158, CREME)): R.camada(f'<path d="{onda(380, 240, a, b, a, .025)}"/>', k, 7)
    d0 = onda(380, 240, 284, 158, 284, .025); R.seco(''.join(anel(380, 210, q, '#000', 6) for q in range(120, 420, 40)), 1, 2.4, f'<path d="{d0}"/>')
    R.camada(f'<clipPath id="p"><path d="{d0}"/></clipPath><g clip-path="url(#p)">'+F([(40,330),(240,324),(420,331),(720,324),(720,470,1),(40,470,1)], '#000')+'</g>', '#dfc58a', 3); porta(Em(R, 380, 340, 1.06), 'aberta', 'arco', TER)
    jabuti(R, 232, 350, .4); prea(R, 538, 350, .36); morcega(R, 220, 196, .3); mariposa(R, 560, 190, .36); salva(R, 'projeto.webp', 84)
def recortes():
    """Papéis pequenos para placas, botões e alternativas: borda cortada à mão, miolo liso. Nove fatias de 30."""
    for nome, cor, lado in (('cru', '#efe7d6', '#bfae8a'), ('folha', '#fdf8ec', '#cdbf9f'), ('noite', NOITE, '#121c2e'), ('terra', '#8f3a22', '#5c2110'), ('ama', AMA, '#b9973f'), ('fechado', '#dfe4ea', '#a3adbd')):
        R = Relevo(300, 300, cor, 1.5, alfa=True, seed=len(nome)+3); r = np.random.default_rng(len(nome)*7)
        def lado_(f): return [(30+i*240/12, (0 if i in (0, 12) else f*.75*math.sin(i*2*math.pi/12+f*9)-f*.75*math.sin(f*9))) for i in range(13)]
        A, B_, C_, D = lado_(1.7), lado_(1.5), lado_(1.6), lado_(1.8); P = [(x, 5+y, 1) for x, y in A]+[(295-y, x, 1) for x, y in B_]+[(300-x, 291-y, 1) for x, y in C_]+[(5+y, 300-x, 1) for x, y in D]
        P = P[:13]+[(284, 8, 1)]+P[13:26]+[(287, 284, 1)]+P[26:39]+[(13, 288, 1)]+P[39:]+[(9, 12, 1)]
        R.camada(g(F(P, '#000', n=2), 0, 4), lado, 1); R.camada(F(P, '#000', n=2), cor, 2, sombra=.2); c, a = R.fim(); yy, xx = np.mgrid[0:450, 0:450]; dist = np.minimum(np.minimum(xx, 449-xx), np.minimum(yy, 449-yy)); lz = np.clip((dist-16)/5, 0, 1)[..., None]; c = c*(1-lz)+hexa(cor)*lz
        grava(c, str(IMG/f'recorte-{nome}.webp'), a, 90)
def livre():
    R = Relevo(900, 600, '#f6e6b4', 1.5, seed=5); R.seco(''.join(anel(450, 250, q, '#000', 6) for q in range(90, 760, 48)), 1.2, 2.4); R.camada(F([(-20,470),(200,458),(460,468),(700,456),(920,466),(920,640,1),(-20,640,1)], '#000'), '#e6c98f', 5); salva(R, 'cena-livre/fundo.webp', alfa=False)
    def peca(n, f): R = Relevo(260, 220, '#7b4a36', 2, alfa=True, seed=len(n)); f(R); salva(R, f'cena-livre/{n}.webp')
    peca('bat', lambda R: morcega(R, 130, 120, .44)); peca('iris', lambda R: suindara(R, 130, 202, .5)); peca('caio', lambda R: jabuti(R, 122, 212, .64)); peca('mel', lambda R: prea(R, 118, 212, .72)); peca('lume', lambda R: mariposa(R, 130, 104, .62))
    peca('porta', lambda R: porta(Em(R, 112, 212, .94), 'aberta', 'arco', TER))
    def lua(R): R.camada(el(130, 110, 86), '#e4c878', 5); R.camada(el(130, 110, 74), AMA, 4); R.camada(el(104, 90, 16), '#e4c878', 2); R.camada(el(156, 134, 22), '#e4c878', 2); R.camada(el(152, 78, 10), '#e4c878', 2)
    def planta(R):
        R.camada(F([(92,150,1),(168,150,1),(156,212,1),(104,212,1)], '#000'), TER, 5); R.camada(F([(86,142,1),(174,142,1),(174,160,1),(86,160,1)], '#000', n=2), TER2, 4)
        for r_, k in ((-62, '#56683e'), (62, '#56683e'), (-32, MUSGO), (32, MUSGO), (0, '#8fa57a')): R.camada(g(F([(0,0),(22,-50),(0,-122,1),(-22,-50)], '#000'), 130, 146, 1, r_), k, 4); R.seco(g(Lx([(0,-8),(0,-108)], '#000', 3), 130, 146, 1, r_), -1, 1.6)
    peca('lua', lua); peca('planta', planta)
    R = Relevo(1200, 630, '#f6e6b4', 1, seed=4); R.seco(''.join(anel(862, 280, q, '#000', 7) for q in range(140, 1100, 54)), 1.3, 2.4)
    for m, k in ((0, '#50658c'), (1, NOITE)): R.camada(f'<path fill-rule="evenodd" d="M-20 -20H1220V650H-20Z{onda(862, 315, 292+m*22, 262+m*18, 9+m, .03)}"/>', k, 10)
    morcega(R, 862, 330, .84); o, _ = letreiro(R, 'Bat.a11y', 52, 300, 112, '', 4); [R.camada(x, CRU_, 4) for x, _ in o]
    for i, l in enumerate(('Escute. Sinta.', 'Abra o caminho.')): o, _ = letreiro(R, l, 54, 372+i*54, 44, '', 2); R.tinta(''.join(x for x, _ in o).replace('<path', '<path fill="#f1dc9a"'))
    c, _ = R.fim(); Image.fromarray((np.clip(c, 0, 1)*255).astype(np.uint8)).save(IMG/'og.jpg', quality=86)
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex: fs = [ex.submit(gruta), ex.submit(texturas), ex.submit(livre)]+[ex.submit(salao, k) for k in (1, 2, 3, 4, 5)]+[ex.submit(projeto), ex.submit(recortes)]; [f.result() for f in fs]
