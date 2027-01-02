"""As figuras das páginas do mundo 5 (480 × 320). Uso: python3 figuras.py"""
from pecas import *
Z = lambda L, n=2: F([p+(1,) for p in L], '#000', n=n)
def abre(cor, s): (IMG/'pagina').mkdir(exist_ok=True); return Relevo(480, 320, cor, 2, seed=s)
def fecha(R, n): salva(R, f'pagina/{n}.webp', 84, (480, 320), alfa=False)
def ponte():
    R = abre('#cdd8e8', 31)
    R.camada(F([(-20,150),(90,118),(200,146),(330,112),(500,140),(500,340,1),(-20,340,1)], '#000'), '#a3b284', 5)
    R.camada(F([(-20,232),(120,222),(260,234),(380,224),(500,232),(500,340,1),(-20,340,1)], '#000'), '#4a6490', 5)
    for y in (256, 284, 306): R.seco(Lx([(x, y+(5 if (x//24) % 2 else -5)) for x in range(-20, 510, 24)], '#000', 4), 1, 2)
    R.camada(F([(-20,176),(70,172),(122,190),(132,340),(-20,340,1)], '#000'), '#6f7d4d', 6); R.camada(F([(500,178),(410,172),(360,190),(350,340),(500,340,1)], '#000'), '#6f7d4d', 6)
    for i in range(4): R.camada(g(Z([(-11,-8),(11,-9),(11,9),(-11,8)]), 132+i*25, 190+i*i*1.6, 1, i*6), TER, 5)
    for i in range(4): R.camada(g(Z([(-11,-8),(11,-9),(11,9),(-11,8)]), 350-i*25, 190+i*i*1.6, 1, -i*6), TER, 5)
    R.camada(g(Z([(-11,-8),(11,-8),(11,8),(-11,8)]), 240, 262, 1, 34), TER, 4)
    R.camada(Lx([(104,178),(150,164),(206,182)], '#000', 6), '#8f3f25', 4); R.camada(Lx([(376,178),(330,164),(274,182)], '#000', 6), '#8f3f25', 4)
    for x in (108, 372): R.camada(Z([(x-6,140),(x+6,140),(x+6,206),(x-6,206)]), '#8f3f25', 5)
    R.camada(Z([(52,96),(62,96),(62,216),(52,216)]), '#8f3f25', 4); R.camada(Z([(12,56),(92,56),(118,84),(92,112),(12,112)]), AMA, 6); R.tinta(Lx([(28,84),(84,84)], TINTA, 9)+Lx([(66,68),(86,84),(66,100)], TINTA, 9)); fecha(R, 'ponte')
def feira():
    R = abre('#f4e6b8', 32); R.camada(Z([(-10,262),(490,262),(490,330),(-10,330)]), '#dfc58a', 4)
    for x in (66, 402): R.camada(Z([(x,70),(x+12,70),(x+12,282),(x,282)]), '#8f3f25', 5)
    for i in range(8): x = 40+i*50; R.camada(F([(x,40,1),(x+50,40,1),(x+50,100,1),(x+25,122),(x,100,1)], '#000'), [TER2, '#fffaf0'][i % 2], 5)
    R.camada(Z([(34,28),(446,28),(446,46),(34,46)]), TER, 5)
    for k, x in enumerate((92, 196, 300)):
        f = [lambda a, b: R.camada(F([(a-17,b+2),(a-8,b-15),(a+10,b-13),(a+18,b+2),(a+6,b+16),(a-10,b+14)], '#000'), '#d9902f', 5), lambda a, b: R.camada(F([(a,b-20),(a+15,b+2),(a+9,b+15),(a-9,b+15),(a-15,b+2)], '#000'), '#5b4470', 5), lambda a, b: [R.camada(el(a+p, b+q, 8), '#6f8c4a', 3) for p, q in ((-9,-8),(9,-8),(0,4),(-12,8),(12,8))]][k]
        for a, b in ((x+24, 176), (x+68, 176), (x+46, 168)): f(a, b)
        R.camada(Z([(x,188),(x+92,188),(x+84,240),(x+8,240)]), '#b98a5c', 6); R.seco(Lx([(x+8,206),(x+84,206)], '#000', 4)+Lx([(x+10,224),(x+82,224)], '#000', 4), 1, 2)
    R.camada(Z([(52,238),(428,238),(428,258),(52,258)]), '#8f3f25', 6); fecha(R, 'feira')
def folhas():
    R = abre('#f7f1e2', 33); R.camada(Lx([(-10,170),(90,150),(200,172),(310,148),(490,166)], '#000', 7), MUSGO, 4)
    for i in range(13): x = 14+i*38; c = i % 2; R.camada(g(F([(0,0,1),(18,-24),(8,-66),(0,-82,1),(-16,-54),(-18,-22)], '#000'), x, 162+(5 if c else -4), 1, (22 if c else 158)+(i % 3)*6), ['#8fa57a', MUSGO, '#a3b284'][i % 3], 6)
    fecha(R, 'folhas')
def grafico(nome='grafico', dias=('ter', 'qua', 'qui', 'sex', 'sáb')):
    R = abre('#fdf8ec', 34); R.camada(Z([(50,262),(450,262),(450,267),(50,267)]), TINTA, 2); o = ''
    for i, (d, v) in enumerate(zip(dias, (40, 45, 50, 60, 180))):
        x = 74+i*76; h = v*1.14; R.camada(Z([(x,262-h),(x+50,262-h),(x+50,262),(x,262)]), TER if v == 180 else NOITE2, 5); R.tinta(''.join(m for m, _ in letreiro(R, str(v), x+(7 if v > 99 else 14), 252-h, 22, TINTA, 0)[0])); R.tinta(''.join(m for m, _ in letreiro(R, d, x+10, 292, 20, TINTA, 0)[0]))
    fecha(R, nome)
def logo_loja():
    R = Relevo(320, 320, '#fff', 2, alfa=True, seed=35); R.camada(el(160,160,150), NOITE, 6); R.camada(el(160,160,128), AMA, 4); mariposa(R, 160, 172, .78); salva(R, 'pagina/logo.webp', 86, (240, 240))
if __name__ == '__main__':
    for f in (ponte, feira, folhas, grafico, logo_loja): f()
    grafico('chart', ('Tue', 'Wed', 'Thu', 'Fri', 'Sat'))
