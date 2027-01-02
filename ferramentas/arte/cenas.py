"""As doze salas da gruta, com a porta fechada, encostada ou aberta. Uso: python3 cenas.py [1 2 …]"""
from pecas import *
from concurrent.futures import ProcessPoolExecutor
PAREDE = [None, (CREME, '#dfc58a', TER, '#8f3f25'), (AZUL, '#a9bad4', NOITE2, NOITE), (ROSA, '#d39a7c', '#a5523a', '#6f3322'), (VERDE, '#a3b284', MUSGO, '#43532f')]
def eco(dentro_, ato, R):
    """A textura de cada salão, em relevo seco: arcos, linhas, ondas e losangos."""
    if ato == 1: R.seco(''.join(anel(415, 250, q, '#000', 5) for q in range(150, 560, 44)), 1, 2.4, dentro_)
    if ato == 2: R.seco(''.join(f'<path d="M{x} -20L{x-160} 440" stroke="#000" stroke-width="4"/>' for x in range(0, 840, 26)), .8, 2, dentro_)
    if ato == 3: R.seco(''.join(Lx([(x, y+(7 if (x//26) % 2 else -7)) for x in range(-20, 660, 26)], '#000', 4.5) for y in range(10, 330, 30)), .9, 2.2, dentro_)
    if ato == 4: R.seco(''.join(f'<path d="M{x} {y-8}L{x+8} {y}L{x} {y+8}L{x-8} {y}Z"/>' for j, y in enumerate(range(20, 330, 30)) for x in range(16+(j % 2)*18, 640, 36)), .9, 2, dentro_)
PORTAS = [None, ('arco', TER, 'vertical'), ('reta', NOITE2, 'quadros'), ('ogiva', '#8f3f25', 'pontos'), ('arco', TER, 'quadros'), ('reta', '#c98f3c', 'pontos'), ('ogiva', MUSGO, 'vertical'), ('redonda', NOITE2, 'ondas'), ('arco', '#5d6b80', 'pontos'), ('ogiva', NOITE, 'vertical'), ('reta', TER, 'vertical'), ('arco', NOITE2, 'quadros'), ('redonda', TER, 'vertical')]
QUEM = [None, 'caio', 'iris', 'lume', 'caio', 'iris', 'mel', 'bat', 'caio', 'mel', 'iris', 'lume', 'bat']
BOCA = lambda m, s_=0: F([(x+math.sin(i*2.1+s_)*6, y+math.cos(i*1.7+s_)*6) for i, (x, y) in enumerate([(m, 90), (m+50, m+6), (200, m), (380, m-4+6), (540, m+4), (620-m, 80), (620-m-4, 220), (620-m, 350), (540, 420-m), (330, 420-m+4), (120, 420-m), (m+4, 350), (m-4, 220)])], '#000')
def cena(a):
    n, estado = a; ato = (n-1)//3+1; par, chao, aro, aro2 = PAREDE[ato]; fm, cor, des = PORTAS[n]
    R = Relevo(620, 420, NOITE, 1.5, vb=(-16, -11, 652, 442), seed=n, alfa=True)
    for m, k in ((8, NOITE2 if ato != 2 else '#4d658f'), (20, aro2), (32, aro), (44, par)): R.camada(BOCA(m, n*.7), k, 7)
    d_ = BOCA(44, n*.7); eco(d_, ato, R)
    pol = f'<clipPath id="c"><path d="{d_.split(chr(34))[1]}"/></clipPath>'; R.camada(pol+f'<g clip-path="url(#c)">{F([(-20,322),(150,316),(330,322),(480,315),(660,322),(660,460,1),(-20,460,1)], "#000")}</g>', chao, 3)
    if estado == 'pronto': R.camada(pol+f'<g clip-path="url(#c)">{F([(355,330,1),(475,330,1),(560,430,1),(270,430,1)], "#000", n=2)}</g>', '#fff6d2', .6, sombra=.1)
    porta(Em(R, 415, 336, 1.12), {'pronto': 'aberta', 'traco': 'encostada', 'tracejado': 'fechada'}[estado], fm, cor, desenho=des)
    # a peça do mundo, grande, na parede da esquerda
    R.camada(F([(146+math.cos(t)*(74+4*math.sin(3*t+n)), 146+math.sin(t)*(74+4*math.cos(2*t+n))) for t in np.linspace(0, 2*math.pi, 13)[:-1]], '#000'), '#f7f1e2', 5); ic(Em(R, 146, 146, 1.26), n)
    if estado == 'pronto':
        q = QUEM[n]
        if q == 'caio': jabuti(R, 222, 358, .54)
        elif q == 'iris': suindara(R, 268, 346, .44)
        elif q == 'mel': prea(R, 212, 358, .62)
        elif q == 'lume': mariposa(R, 250, 286, .42)
        else: morcega(R, 226, 272, .27)
    c, al = R.fim()
    if estado == 'tracejado': l = c.mean(2, keepdims=True); c = (c*1.05-l*.05)*np.array([.66, .62, .62], np.float32)+.02
    grava(c, str(IMG/f'cena-{n:02d}-{estado}.webp'), al, 82)
if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1:]] or range(1, 13)
    with ProcessPoolExecutor(4) as ex: list(ex.map(cena, [(n, e) for n in ns for e in ('pronto', 'traco', 'tracejado')]))
