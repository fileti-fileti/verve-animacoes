"""Arte estática 16:9 (3840×2160): a velha teoria quântica (1900–1925) como retalhos sem fundamento comum.

Quatro colunas na ordem do tempo (linha do tempo ORDINAL, não proporcional aos anos): retrato, nome, ano, um
esquema e, em duas delas, a regra quântica da vez. Embaixo, guias pontilhadas descem das quatro regras e
convergem num "?" dourado: de onde vinham as regras? Ninguém sabia.
  Planck (1900)      curvas de corpo negro reais (lei de Planck, T = 4000, 5000, 6000 K, mesma escala) e a
                     curva clássica de Rayleigh–Jeans (6000 K, tracejada) que diverge; faixa do visível sob o eixo.
                     Regra: E = nhf (energia dos osciladores).
  Einstein (1905)    placa de metal, fóton azul chegando, elétron ejetado com rastro.
  Bohr (1913)        núcleo + órbitas n = 1, 2, 3 com r ∝ n² (a0 = 16,7 px; núcleo e elétron reduzidos para caber),
                     emissão 3 → 2 com fóton de 656 nm (λ do desenho ∝ λ). Regra: L = nħ.
  Sommerfeld (1916)  n = 3, k = 1, 2, 3: elipses de mesmo a com o núcleo no FOCO, b/a = k/n.
Fotos (duotom navy, recorte circular só no rosto) em referencias/: *_foto.png e rutherford_bohr_fotos.png.
Texto (fora das equações) em CAIXA ALTA com estilo.caixa_alta: título e nomes medium, anos light. Fundo transparente.

Uso:  .venv/bin/python cenas/00_artes/velha_teoria_quantica.py renders/00_artes/velha_teoria_quantica.png
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "05_sommerfeld"))
import numpy as np
import cairo
from estilo import *
from estilo.tipo import Equacao, Seq, T, Esp
from arte_rutherford_bohr import duotom

RAIZ = os.path.join(AQUI, "..", "..")
REF = os.path.join(RAIZ, "referencias")
# nome -> (arquivo, (centro x, y), raio) do recorte na foto; None = medalhão vazio
FOTOS = {"Planck": ("planck_foto.png", (500.0, 300.0), 235.0),
         "Einstein": ("einstein_foto.png", (410.0, 425.0), 270.0),
         "Bohr": ("rutherford_bohr_fotos.png", (905.0, 245.0), 185.0),
         "Sommerfeld": ("sommerfeld_foto.png", (390.0, 335.0), 245.0)}
COLS = [("Planck", "1900", 270.0), ("Einstein", "1905", 730.0), ("Bohr", "1913", 1190.0), ("Sommerfeld", "1916", 1650.0)]
Y_FOTO, R_FOTO = 255.0, 62.0
Y_NOME, Y_ANO = 362.0, 404.0
Y_ESQ = 600.0                   # centro vertical dos esquemas
Y_EQ = 815.0                    # eixo das equações
Q = (960.0, 985.0)              # o "?"


def retrato(cr, img, rec, c, R):
    for i in range(10):                                  # sombra suave
        cr.arc(c[0] + 2, c[1] + 4, R + 1 + i * 1.2, 0, 2 * math.pi)
        cr.set_source_rgba(*SHADOW, 0.025); cr.fill()
    cr.save(); cr.arc(*c, R, 0, 2 * math.pi); cr.clip()
    if img is None:
        cr.set_source_rgb(*SLAB); cr.paint()
    else:
        (fx, fy), fr = rec; k = R / fr
        cr.translate(c[0] - fx * k, c[1] - fy * k); cr.scale(k, k)
        cr.set_source_surface(img, 0, 0); cr.get_source().set_filter(cairo.FILTER_BEST); cr.paint()
    cr.restore()
    traco_brilho(cr, lambda: (cr.new_sub_path(), cr.arc(*c, R + 0.5, 0, 2 * math.pi)), GOLD, 0.95, 2.4, 0.6)


# ------------------------------------------------------------------ esquemas
def planck(cr, cx, cy):
    """B_λ(T) ∝ λ⁻⁵ / (exp(hc/λkT) − 1); eixo λ de 0 a 2000 nm. Rayleigh–Jeans: B ∝ T/λ⁴."""
    x0, y0, LX, LY = cx - 180, cy + 120, 360.0, 250.0
    lam = np.linspace(60, 2000, 600)                    # nm
    c2 = 1.4388e7                                        # hc/k em nm·K
    B = lambda T: lam ** -5 / np.expm1(c2 / (lam * T))
    bmax = B(6000.0).max()
    px = lambda l: x0 + (l / 2000.0) * (LX - 20)
    for l in np.arange(380, 781, 2):                     # faixa do visível sob o eixo (λ real)
        cr.rectangle(px(l), y0 + 9, px(l + 2) - px(l) + 0.4, 9); cr.set_source_rgba(*wl_rgb(l), 0.85); cr.fill()
    # Rayleigh–Jeans (6000 K), mesma normalização; recorte no topo do gráfico
    rj = (lam ** -4 * 6000.0 / c2) / bmax
    ok = rj < 1.12
    curva(cr, list(zip(px(lam[ok]), y0 - LY * 0.86 * rj[ok])), a=0.55, lw=3.0, dash=(12, 10), col=GOLD)
    for T_, col in ((4000.0, COR_NIVEL[3]), (5000.0, COR_NIVEL[2]), (6000.0, COR_NIVEL[1])):
        b = B(T_) / bmax
        curva(cr, list(zip(px(lam), y0 - LY * 0.86 * b)), a=1.0, lw=4.0, col=col)
    eixos(cr, x0, y0, LX, LY)


def einstein(cr, cx, cy):
    sx, sy, sw, sh = cx - 175, cy + 40, 350.0, 82.0
    metal_slab(cr, sx, sy, sw, sh)
    rng = np.random.default_rng(3)
    for row, yy in enumerate((sy + 27, sy + 57)):
        for i in range(6):
            x = sx + 38 + i * 55 + (27 if row else 0)
            if x > sx + sw - 25: continue
            ion(cr, x, yy, 12)
    for i in range(5):
        electron(cr, sx + 55 + i * 62 + rng.uniform(-6, 6), sy + 42 + rng.uniform(-6, 6), 0.9, 0.75)
    hit = (cx - 20, sy)
    d = np.array([0.62, 0.785]); d /= np.linalg.norm(d)        # fóton azul chegando de cima/esquerda
    beam = 112.0
    packet(cr, (hit[0] - d[0] * beam, hit[1] - d[1] * beam), d, 24, 1.0, BLU, glow=0.8)
    brilho(cr, *hit, 34, BLU, 0.8)
    v = np.array([0.55, -0.835]); v /= np.linalg.norm(v)       # elétron ejetado
    p = np.array(hit) + v * 170
    g = cairo.LinearGradient(*hit, *p)
    g.add_color_stop_rgba(0, *NAVY, 0); g.add_color_stop_rgba(1, *NAVY, 0.45)
    cr.move_to(*(np.array(hit) + v * 30)); cr.line_to(*p); cr.set_source(g)
    cr.set_line_width(7); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    electron(cr, *p)


def bohr(cr, cx, cy):
    a0 = 16.7
    for n in (1, 2, 3):
        orbita_estacionaria(cr, cx, cy, a0 * n * n, COR_NIVEL[n], 0.9, 3.0, 0.8)
    ion(cr, cx, cy, 9)
    th = math.radians(35)                                 # saída do fóton (radial, a partir de n = 3)
    u = np.array([math.cos(th), -math.sin(th)])
    p3 = np.array([cx, cy]) + u * a0 * 9
    halo_traco(cr, lambda: (cr.new_sub_path(), cr.arc(cx, cy, a0 * 9, 0, 2 * math.pi)), wl_rgb(656), 0.35, 4.0)
    brilho(cr, *p3, 30, wl_rgb(656), 0.7)
    packet(cr, p3 + u * 105, u, 46, 1.0, wl_rgb(656), L=130, glow=0.8)
    p2 = np.array([cx, cy]) + np.array([math.cos(th + 0.9), -math.sin(th + 0.9)]) * a0 * 4
    brilho(cr, *p2, 22, COR_NIVEL[2], 0.8)
    electron(cr, *p2, 1.0, 0.85)


def sommerfeld(cr, cx, cy):
    n, a = 3, 112.0
    F = np.array([cx - 45.0, cy])
    s = np.linspace(0, 2 * math.pi, 400)
    for k, rot in ((3, 0.0), (2, math.radians(140)), (1, math.radians(-25))):
        b = a * k / n; c = math.sqrt(a * a - b * b)
        x = c + a * np.cos(s); y = b * np.sin(s)               # foco esquerdo da elipse na origem
        R_ = np.array([[math.cos(rot), -math.sin(rot)], [math.sin(rot), math.cos(rot)]])
        P = (R_ @ np.stack([x, y])).T * [1, -1] + F
        al, lw = (0.55, 2.6) if k == n else (0.9, 3.2)
        def tr(P=P):
            cr.new_sub_path(); cr.move_to(*P[0])
            for q in P[1:]: cr.line_to(*q)
            cr.close_path()
        traco_brilho(cr, tr, COR_NIVEL[3] if k == n else COR_NIVEL[2 if k == 2 else 1], al, lw, 0.7)
        if k == 1: pe = P[40]
    ion(cr, *F, 10)
    electron(cr, *pe, 1.0, 0.85)


ESQ = {"Planck": planck, "Einstein": einstein, "Bohr": bohr, "Sommerfeld": sommerfeld}


class Arte:
    DUR = 1 / 30

    def __init__(self):
        self.img = {}
        for nome, f in FOTOS.items():
            self.img[nome] = None if f is None else (duotom(cairo.ImageSurface.create_from_png(os.path.join(REF, f[0]))), (f[1], f[2]))
        self.eq = {"Planck": Equacao(Seq(T("E"), T(" = "), T("n"), T("h"), T("f")), 60),
                   "Bohr": Equacao(Seq(T("L"), T(" = "), T("n"), T("ħ")), 60)}

    def draw(self, cr, t):
        caixa_alta(cr, "Velha teoria quântica", 960, 104, 62, "medium", NAVY, esp=0.06)
        caixa_alta(cr, "1900 – 1925", 960, 150, 32, "light", esp=0.12)
        cr.set_source_rgba(*GOLD, 0.9); cr.rectangle(920, 172, 80, 3); cr.fill()
        # linha do tempo (ordinal) passando pelos retratos, some nas pontas
        lg = cairo.LinearGradient(90, 0, 1830, 0)
        for s_, al in ((0, 0), (0.08, 0.35), (0.92, 0.35), (1, 0)): lg.add_color_stop_rgba(s_, *NAVY, al)
        cr.rectangle(90, Y_FOTO - 1.25, 1740, 2.5); cr.set_source(lg); cr.fill()
        # guias: das regras e esquemas ao "?"
        for nome, _, x in COLS:
            y_a = Y_EQ + 48 if nome in self.eq else Y_ESQ + 175
            pts = [(x, y_a), (x, y_a + 40), (Q[0] + (x - Q[0]) * 0.10, Q[1] - 30)]
            cr.move_to(*pts[0]); cr.curve_to(x, Q[1] - 60, *pts[2], *pts[2])
            cr.set_source_rgba(*NAVY, 0.4); cr.set_line_width(2); cr.set_dash([3, 8]); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.stroke(); cr.set_dash([])
        brilho(cr, *Q, 70, GOLD, 0.55)
        Equacao(T("?", it=False), 84, GOLD).draw(cr, Q[0], Q[1], "c", 1.0, glow=0.8)
        for nome, ano, x in COLS:
            im = self.img[nome]
            retrato(cr, im[0] if im else None, im[1] if im else None, (x, Y_FOTO), R_FOTO)
            caixa_alta(cr, nome, x, Y_NOME + 13, 34, "medium", NAVY)
            caixa_alta(cr, ano, x, Y_ANO + 11, 28, "light", esp=0.12)
            ESQ[nome](cr, x, Y_ESQ)
            if nome in self.eq: self.eq[nome].draw(cr, x, Y_EQ, "c")


if __name__ == "__main__":
    out = sys.argv[1]; base = out[:-4]
    escala = 1 if "--prev" in sys.argv else 2          # --prev: 1920×1080 para conferir

    class Fig(Arte):
        def draw(self, cr, t): cr.scale(escala, escala); super().draw(cr, t)
    render(Fig(), base, [0.0], size=(1920 * escala, 1080 * escala), fundo=False)
    os.replace(f"{base}_0000.png", out)
