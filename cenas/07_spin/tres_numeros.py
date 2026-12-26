"""Vídeo 10 (spin), "As limitações da velha teoria quântica", 1º parágrafo: os três números de Bohr–Sommerfeld.
Qualitativo, no estilo da p16 (painéis de números quânticos). Rótulos: só os cabeçalhos n, ℓ, m_ℓ (estilo.tipo).

spin_01_tres_numeros (28 s):
    0–6,4   Bohr: um círculo (n = 3) ampliado no centro; em 4,6 s ("Sommerfeld") duas cópias se achatam nas elipses
            ℓ = 1 e ℓ = 0 (mesmo a, núcleo no foco).
    6,4–8,4 as elipses viram fantasmas, o átomo encolhe e vira o painel central (ℓ); surgem os painéis n e m_ℓ.
    9,9     n: pulso; o elétron troca n = 1 → 2 → 3 → 2 (tamanho) e o nível de energia atual ganha halo.
    13,4    ℓ: pulso; troca ℓ = 2 → 1 → 0 → 1 (forma).
    17,0    m_ℓ: pulso; a órbita inclina m = 2 → 1 → 0 → −1 → −2 → 1 (orientação em relação ao eixo).
    21,6    síntese ("tríade satisfatória"): os três pulsam juntos e ganham ✓; quadro parado até 28 s.

Física (qualitativa, como na p16): a = 55·n no painel n (real ∝ n²); níveis Eₙ ∝ −1/n² (escala própria);
no ℓ, n = 3, b/a = (ℓ + 1)/3; no m_ℓ, ℓ = 2 e cos θ = m/ℓ.
Uso:
    .venv/bin/python cenas/07_spin/tres_numeros.py renders/07_spin/spin_01_tres_numeros.mp4
    .venv/bin/python cenas/07_spin/tres_numeros.py previews/s01 --frames 5.5,12,19,25
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
from estilo import *
from bohr import pulso, fade_group
from sommerfeld import elipse
from elipses import eletron_kep, e_de
from quatro_numeros import estados, orbita3d, per
from zeeman_stark import certo

C3 = COR_NIVEL[3]


class TresNumeros:
    DUR = 28.0
    XC = (400.0, 960.0, 1520.0); YC = 470.0; YH = 200.0; Y_OK = 975.0
    A_L = 150.0; R_M = 135.0
    T_FADE, T_ELI, D_ELI, T_GH, T_ZOOM, T_PAN = 0.3, 4.6, 1.6, 6.4, 6.6, 7.6
    Z0 = 1.45
    T_SOL = (9.9, 13.4, 17.0)                                   # pulso de cada número quando é citado
    T_N, V_N = (-1.0, 10.5, 11.5, 12.5), (1, 2, 3, 2)
    T_L, V_L = (-1.0, 14.0, 15.0, 16.0), (2, 1, 0, 1)
    T_M, V_M = (-1.0, 17.6, 18.4, 19.2, 20.0, 20.8), (2, 1, 0, -1, -2, 1)
    T_SIN = 21.6; T_OK = (22.4, 22.9, 23.4)
    YN = {1: 860.0, 2: 740.0, 3: 718.0}                         # níveis: y = 860 − 160·(1 − 1/n²)

    def __init__(self):
        r = lambda s: Equacao(T(s), 64)
        self.h = [r("n"), r("ℓ"), Equacao(Idx(T("m"), sub=T("ℓ")), 64)]
        self.NL = (self.XC[1] + self.A_L * e_de(1, 3) / 2, self.YC)   # foco do painel ℓ, centra o conjunto
        self.M0 = 1.2

    def gs(self, i):
        return pulso(self._t, self.T_SOL[i] + 0.3, 0.3, 2.0) + pulso(self._t, self.T_SIN + 0.3, 0.3, 2.0)

    # ------------------------------------------------------------------ painéis
    def painel_n(self, cr, t):
        cx, cy = self.XC[0], self.YC
        est = estados(t, self.T_N, self.V_N)
        cur = [v for v, w in est if w > 0.5]
        for n in (1, 2, 3):
            if n not in cur: orbita_estacionaria(cr, cx, cy, 55 * n, COR_NIVEL[n], 0.30, 3.0, 0.5)
        for n, w in est:
            if w <= 0.01: continue
            def f(n=n):
                orbita_estacionaria(cr, cx, cy, 55 * n, COR_NIVEL[n], 0.95, 4.0, 1.0 + 3.0 * self.gs(0))
                th = 0.8 + 2 * math.pi * t / per(n)
                pts = [(cx + 55 * n * math.cos(u), cy - 55 * n * math.sin(u))
                       for u in np.linspace(th - 2 * math.pi * 0.24 / per(n), th, 16)]
                rastro_curvo(cr, pts, 1.0, 1.0); electron(cr, *pts[-1], 1.0, 1.0)
            fade_group(cr, w, f)
        ion(cr, cx, cy, 13)
        # níveis de energia (o n fixa a energia)
        x0, x1 = cx - 130, cx + 130
        dashed_line(cr, [(cx, cy + 178), (cx, self.YN[3] - 16)], NAVY, 0.30, 1.6, (3, 7))
        for n in (1, 2, 3):
            w = sum(wt for v, wt in est if v == n)
            if w > 0.01: halo_traco(cr, lambda y=self.YN[n]: (cr.move_to(x0, y), cr.line_to(x1, y)), COR_NIVEL[n], 0.9 * w, 4.5)
            nivel(cr, x0, x1, self.YN[n], COR_NIVEL[n], 0.95, 4.5, 1.0 + 1.5 * w * self.gs(0))

    def painel_l(self, cr, t, intro=False):
        N = self.NL; a = self.A_L
        est = estados(t, self.T_L, self.V_L)
        cur = [v for v, w in est if w > 0.5]
        ke = smooth((t - self.T_ELI) / self.D_ELI)             # achatamento das cópias
        kg = smooth((t - self.T_GH) / 0.8)                      # cópias viram fantasmas
        for l in (2, 1, 0):
            if l in cur: continue
            b = a * (1 + (((l + 1) / 3) - 1) * ke)
            al = (0.95 - 0.65 * kg) * smooth((t - self.T_ELI) / 0.3) if l != 2 else 0.30
            if al > 0.01: elipse(cr, N, a, b, 0.0, C3, al, 3.0 + 1.0 * (1 - kg), 0.5 + 0.5 * (1 - kg))
        for l, w in est:
            if w <= 0.01: continue
            def f(l=l):
                elipse(cr, N, a, a * (l + 1) / 3, 0.0, C3, 0.95, 4.0, 1.0 + 3.0 * self.gs(1))
                eletron_kep(cr, N, a, e_de(l + 1, 3), 0.0, t, per(2.4), self.M0, 1.0)
            fade_group(cr, w, f)
        ion(cr, *N, 13)

    def painel_m(self, cr, t):
        cx, cy = self.XC[2], self.YC
        est = estados(t, self.T_M, self.V_M)
        u_e = -2 * math.pi * t / per(2.4)
        dashed_line(cr, [(cx, cy + 200), (cx, cy - 200)], NAVY, 0.30, 1.6, (3, 7))
        cur = [v for v, w in est if w > 0.5]
        for m in (2, 1, 0, -1, -2):
            if m not in cur:
                fade_group(cr, 0.22, lambda m=m: orbita3d(cr, cx, cy, self.R_M, math.acos(m / 2), u_e, 1.0, eletron=False))
        for m, w in est:
            if w <= 0.01: continue
            g = 1.5 * self.gs(2)
            fade_group(cr, w, lambda m=m, g=g: orbita3d(cr, cx, cy, self.R_M, math.acos(m / 2), u_e, 1.0, g=g))

    # ------------------------------------------------------------------ quadro
    def draw(self, cr, t):
        self._t = t
        ap = smooth((t - self.T_PAN) / 0.8)
        for x in (680.0, 1240.0):
            cr.set_source_rgba(*NAVY, 0.15 * ap); cr.rectangle(x - 1, 160, 2, 860); cr.fill()
        # painel central: começa ampliado (Bohr → Sommerfeld) e encolhe para o lugar
        z = self.Z0 + (1 - self.Z0) * smooth((t - self.T_ZOOM) / 1.4)
        cx, cy = self.XC[1], self.YC
        def central():
            cr.save(); cr.translate(cx, cy); cr.scale(z, z); cr.translate(-cx, -cy)
            self.painel_l(cr, t); cr.restore()
        fade_group(cr, smooth((t - self.T_FADE) / 0.8), central)
        fade_group(cr, ap, lambda: self.painel_n(cr, t))
        fade_group(cr, ap, lambda: self.painel_m(cr, t))
        for i in range(3):
            k = smooth((t - self.T_PAN) / 0.7)
            self.h[i].draw(cr, self.XC[i], self.YH + 10 * (1 - k), "c", k, glow=1.5 * self.gs(i))
            kok = smooth((t - self.T_OK[i]) / 0.5)
            if kok > 0.01:
                certo(cr, self.XC[i], self.Y_OK, kok, 0.7 + 0.3 * kok, 1.0 + 1.5 * pulso(t, self.T_OK[i] + 0.5, 0.15, 1.0))


if __name__ == "__main__":
    out = sys.argv[1]
    st = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(TresNumeros(), out, st)
