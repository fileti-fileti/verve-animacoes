"""Arte estática 1920×1080: Rutherford ("pai da física nuclear") e Bohr ("pai da física atômica").
Fotos de referencias/rutherford_bohr_fotos.png em duotom navy -> branco, recortadas em círculo.
Rutherford: trajetórias de partículas α em hipérboles de Coulomb reais em torno do retrato (o retrato faz o papel
do núcleo; distância de máxima aproximação frontal d = 80 px; parâmetros de impacto ±250–360 px). Bohr: órbitas estacionárias concêntricas (COR_NIVEL).

Uso:  .venv/bin/python cenas/05_sommerfeld/arte_rutherford_bohr.py renders/05_sommerfeld/arte_rutherford_bohr.png
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cairo
from estilo import *
from sommerfeld import rotulo

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FOTO = os.path.join(RAIZ, "referencias", "rutherford_bohr_fotos.png")
CINZA = CINZA_EQ
R = 255.0
CR, CB = (560.0, 430.0), (1360.0, 430.0)
# recortes na foto original (centro, raio) em px
REC_R, REC_B = ((262.0, 300.0), 262.0), ((920.0, 330.0), 255.0)


def duotom(src):
    """Foto -> superfície ARGB em duotom (sombras navy, luzes quase brancas), com leve curva de contraste."""
    w, h = src.get_width(), src.get_height()
    a = np.ndarray((h, src.get_stride() // 4, 4), np.uint8, src.get_data())[:, :w, :3].astype(float) / 255
    g = 0.114 * a[..., 0] + 0.587 * a[..., 1] + 0.299 * a[..., 2]          # BGR
    g = np.clip((g - 0.04) / 0.92, 0, 1); g = g * g * (3 - 2 * g) * 0.55 + g * 0.45
    lo, hi = np.array(NAVY)[::-1] * 0.85, np.array(hexc("#f6f9fb"))[::-1]
    out = lo + (hi - lo) * g[..., None]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    b = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())
    b[:, :w, :3] = (out * 255).astype(np.uint8); b[:, :w, 3] = 255
    s.mark_dirty(); return s


def retrato(cr, img, rec, c):
    (fx, fy), fr = rec
    k = R / fr
    cr.save()                                          # sombra suave
    for i in range(14):
        cr.arc(c[0] + 4, c[1] + 7, R + 2 + i * 1.6, 0, 2 * math.pi)
        cr.set_source_rgba(*SHADOW, 0.022); cr.fill()
    cr.restore()
    cr.save(); cr.arc(*c, R, 0, 2 * math.pi); cr.clip()
    cr.translate(c[0] - fx * k, c[1] - fy * k); cr.scale(k, k)
    cr.set_source_surface(img, 0, 0); cr.get_source().set_filter(cairo.FILTER_BEST); cr.paint()
    cr.restore()
    traco_brilho(cr, lambda: (cr.new_sub_path(), cr.arc(*c, R + 1, 0, 2 * math.pi)), GOLD, 0.95, 3.0, 0.8)


def hiperbole(c, b, d, lado=-1, L=900.0):
    """Trajetória de uma α (repulsão coulombiana) vinda de x = −∞ com parâmetro de impacto b, centro em c.
    Órbita: 1/r = (1/b) sen φ + (d / 2b²)(cos φ − 1), φ medido a partir da direção de chegada (forma de Rutherford)."""
    th = 2 * math.atan(d / (2 * abs(b)))             # ângulo de espalhamento
    phis = np.linspace(1e-3, math.pi - th - 1e-3, 900)
    u = np.sin(phis) / abs(b) + d / (2 * b * b) * (np.cos(phis) - 1)
    ok = u > 1 / L; phis, r = phis[ok], 1 / u[ok]
    # posição: chega pela esquerda (direção +x) à altura b; φ = ângulo polar medido a partir de −x
    x = -r * np.cos(phis); y = r * np.sin(phis) * np.sign(b)
    return np.stack([c[0] + x, c[1] - y], -1)


def alfas(cr):
    d = 80.0
    for b in (-360.0, -300.0, -250.0, 250.0, 300.0, 360.0):
        P = hiperbole(CR, b, d)
        P = P[(P[:, 0] > -50) & (P[:, 0] < 900) & (P[:, 1] > -50) & (P[:, 1] < 830)]
        if len(P) < 2: continue
        n = len(P)
        for i in range(0, n - 1, 3):                  # degradê: some nas pontas
            k = i / n; al = 0.55 * math.sin(math.pi * k) ** 0.7
            cr.move_to(*P[i]); cr.line_to(*P[min(i + 3, n - 1)])
            cr.set_source_rgba(*TEAL, al); cr.set_line_width(2.6); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        j = int(0.78 * n); particle(cr, *P[j], 8, TEAL, 0.9, 1.6)


def orbitas(cr):
    for n, r in ((1, R + 42), (2, R + 88), (3, R + 140)):
        orbita_estacionaria(cr, *CB, r, COR_NIVEL[n], 0.85, 3.2, 0.9)
    th = math.radians(28); r = R + 88
    brilho(cr, CB[0] + r * math.cos(th), CB[1] - r * math.sin(th), 26, COR_NIVEL[2], 0.9)
    electron(cr, CB[0] + r * math.cos(th), CB[1] - r * math.sin(th))


class Arte:
    DUR = 1 / 30

    def __init__(self):
        self.img = duotom(cairo.ImageSurface.create_from_png(FOTO))
        self.nR, self.nB = rotulo("Ernest Rutherford", 58), rotulo("Niels Bohr", 58)
        self.eR, self.eB = rotulo("pai da física nuclear", 38), rotulo("pai da física atômica", 38)

    def draw(self, cr, t):
        g = cairo.LinearGradient(0, 0, 0, 1080)
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *BOX_TINT)
        cr.rectangle(0, 0, 1920, 1080); cr.set_source(g); cr.fill()
        alfas(cr); orbitas(cr)
        retrato(cr, self.img, REC_R, CR); retrato(cr, self.img, REC_B, CB)
        for c, n, e in ((CR, self.nR, self.eR), (CB, self.nB, self.eB)):
            n.draw(cr, c[0], 900, "c", 1.0, termos={i: dict(cor=NAVY) for i in [None]})
            cr.set_source_rgba(*GOLD, 0.9); cr.rectangle(c[0] - 40, 944, 80, 3); cr.fill()
            e.draw(cr, c[0], 990, "c", 1.0)


if __name__ == "__main__":
    out = sys.argv[1]; base = out[:-4]
    render(Arte(), base, [0.0])
    os.replace(f"{base}_0000.png", out)
