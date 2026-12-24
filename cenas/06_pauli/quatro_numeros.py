"""Vídeo 09 (Pauli): o quarto número quântico de Sommerfeld (1920). Qualitativo. Rótulos: só os cabeçalhos
n, ℓ, m_ℓ, j (estilo.tipo, cinza). Fundo branco.

Modos:
    quatro_numeros  p16 (41 s). Os três primeiros painéis surgem juntos, sólidos, já na síntese; cada um ganha um
                    pulso de brilho (órbita + cabeçalho) quando é citado (10,0 / 11,3 / 12,6); o painel j vai de 15 a 41 s.
                    Nos três primeiros, mudar o número muda o desenho da órbita:
                    n -> tamanho (n = 1, 2, 3), ℓ -> forma (círculo -> elipses, mesmo a), m_ℓ -> orientação (órbita
                    em perspectiva, 5 inclinações). Síntese de cada painel: os outros valores em fantasma.
                    Os três esmaecem; no painel j a órbita fica idêntica enquanto o número alterna entre 2 valores:
                    só um nível de energia se divide em dois (o dubleto), com halo no subnível atual.

Física (qualitativa): a = 55·n no painel n (real ∝ n²); no ℓ, n = 3, b/a = (ℓ + 1)/3 com o núcleo no foco e o
mesmo período (mesmo a); no m_ℓ, ℓ = 2 e cos θ = m/ℓ (como na p10/p11). O j é o número quântico interno de
Sommerfeld (1920), criado para os dubletos e multipletos: não corresponde a nenhum traço da órbita.
Uso:
    .venv/bin/python cenas/06_pauli/quatro_numeros.py quatro_numeros renders/06_pauli/pauli_16_quatro_numeros.mp4
    .venv/bin/python cenas/06_pauli/quatro_numeros.py quatro_numeros previews/pq16 --frames 5,17,27
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from sommerfeld import elipse
from elipses import eletron_kep, e_de
from numeros import proj
from zeeman_stark import certo

C3 = COR_NIVEL[3]
PHI = math.radians(18)


def per(n): return 4.0 * (n / 2) ** 1.5                       # período no desenho (T ∝ a^1,5)


def estados(t, tempos, valores, d=0.6):
    """Lista [(valor, peso)] com crossfade de d s em cada troca."""
    i = sum(1 for tm in tempos if t >= tm) - 1
    if i < 0: return [(valores[0], 0.0)]
    if i > 0:
        c = smooth((t - tempos[i]) / d)
        if c < 1: return [(valores[i - 1], 1 - c), (valores[i], c)]
    return [(valores[i], 1.0)]


def orbita3d(cr, cx, cy, R, th, u_e, a, col=C3, Llen=110.0, g=0.0, eletron=True, phi=PHI):
    """Órbita circular de raio R com normal (L) inclinada de th em relação à vertical, vista de cima (phi)."""
    L = (math.sin(th), math.cos(th), 0.0); e1 = (math.cos(th), -math.sin(th), 0.0); e2 = (0.0, 0.0, 1.0)
    def pt(u): return proj(cx, cy, tuple(R * (math.cos(u) * e1[j] + math.sin(u) * e2[j]) for j in range(3)), phi)
    P = [pt(u) for u in np.linspace(0, 2 * math.pi, 241)]
    def metade(frente):
        segs, cur = [], []
        for x, y, z in P:
            if (z >= -1e-6) == frente: cur.append((x, y))
            elif cur: segs.append(cur); cur = []
        if cur: segs.append(cur)
        return segs
    def tr(segs):
        for s in segs:
            cr.move_to(*s[0])
            for q in s[1:]: cr.line_to(*q)
    xe, ye, ze = pt(u_e)
    traco_brilho(cr, lambda: tr(metade(False)), col, 0.40 * a, 3.5, 0.5)
    if eletron and ze < -1e-6: electron(cr, xe, ye, 0.75 * a, 1.0)
    ion(cr, cx, cy, 13)
    xL, yL, _ = proj(cx, cy, tuple(Llen * c for c in L), phi)
    seta_brilho(cr, cx, cy, xL, yL, NAVY, a, 5.0, 20, 0.6)
    traco_brilho(cr, lambda: tr(metade(True)), col, 0.95 * a, 4.0, 1.0 + 2.0 * g)
    if eletron and ze >= -1e-6: electron(cr, xe, ye, a, 1.0)


class QuatroNumeros:
    DUR = 41.0
    XC = (240.0, 720.0, 1200.0, 1680.0); YC = 520.0; YH = 200.0
    # os três painéis surgem juntos já na síntese (valores no passado), esmaecidos; ficam sólidos um a um
    T_IN = 0.3                                                 # todos sólidos; o destaque é um pulso de brilho
    T_SOL = (10.0, 11.3, 12.6)
    T_N = (-3.0, -2.0, -1.0); T_NS = -1.0                      # painel n
    A_L = 130.0; T_L = (-3.0, -2.0, -1.0); T_LS = -1.0         # painel ℓ (n = 3, a fixo): ℓ = 2, 1, 0
    R_M = 135.0; T_M = tuple(0.3 + 1.6 * k for k in range(9)); T_MS = -1.0   # painel m_ℓ (ℓ = 2): vai e volta
    # j (15–41 s)
    T_ESM, T_J, T_SPL, D_SPL = 15.0, 15.0, 17.5, 1.6
    T_JV = (20.0, 23.5, 27.0, 30.5, 34.0)                      # trocas de j (alternando os 2 valores)
    YJ, DJ = 820.0, 26.0                                       # nível do painel j e meia separação do dubleto

    def __init__(self):
        r = lambda s: Equacao(T(s), 64)
        self.h = [r("n"), r("ℓ"), Equacao(Idx(T("m"), sub=T("ℓ")), 64), r("j")]
        self.NL = (self.XC[1] + 61.0, self.YC)                 # núcleo (foco) do painel ℓ, centra o conjunto
        self.M0 = 1.2

    def cab(self, cr, i, t0):
        k = smooth((self._t - t0) / 0.7)
        self.h[i].draw(cr, self.XC[i], self.YH + 10 * (1 - k), "c", k * self._esm(i), glow=1.5 * self.gs(i))

    def _esm(self, i): return 1.0

    def gs(self, i):
        tc = self.T_SOL[i] if i < 3 else self.T_J + 0.6
        return pulso(self._t, tc + 0.3, 0.3, 2.0)

    def painel_n(self, cr, t):
        cx, cy = self.XC[0], self.YC
        est = estados(t, self.T_N, (1, 2, 3))
        ks = smooth((t - self.T_NS) / 1.0)
        cur = [v for v, w in est if w > 0.5]
        for n in (1, 2, 3):
            if n not in cur: orbita_estacionaria(cr, cx, cy, 55 * n, COR_NIVEL[n], 0.30 * ks, 3.0, 0.5)
        for n, w in est:
            if w <= 0.01: continue
            def f(n=n):
                orbita_estacionaria(cr, cx, cy, 55 * n, COR_NIVEL[n], 0.95, 4.0, 1.0 + 3.0 * self.gs(0))
                th = 0.8 + 2 * math.pi * t / per(n)
                pts = [(cx + 55 * n * math.cos(u), cy - 55 * n * math.sin(u)) for u in np.linspace(th - 2 * math.pi * 0.24 / per(n), th, 16)]
                rastro_curvo(cr, pts, 1.0, 1.0); electron(cr, *pts[-1], 1.0, 1.0)
            fade_group(cr, w, f)
        ion(cr, cx, cy, 13)

    def painel_l(self, cr, t):
        N = self.NL; a = self.A_L
        est = estados(t, self.T_L, (2, 1, 0))
        ks = smooth((t - self.T_LS) / 1.0)
        cur = [v for v, w in est if w > 0.5]
        for l in (2, 1, 0):
            if l not in cur: elipse(cr, N, a, a * (l + 1) / 3, 0.0, C3, 0.30 * ks, 3.0, 0.5)
        for l, w in est:
            if w <= 0.01: continue
            def f(l=l):
                elipse(cr, N, a, a * (l + 1) / 3, 0.0, C3, 0.95, 4.0, 1.0 + 3.0 * self.gs(1))
                eletron_kep(cr, N, a, e_de(l + 1, 3), 0.0, t, per(2.4), self.M0, 1.0)
            fade_group(cr, w, f)
        ion(cr, *N, 13)

    def painel_m(self, cr, t):
        cx, cy = self.XC[2], self.YC
        est = estados(t, self.T_M, (2, 1, 0, -1, -2, -1, 0, 1, 2))
        ks = smooth((t - self.T_MS) / 1.0)
        u_e = -2 * math.pi * t / per(2.4)
        dashed_line(cr, [(cx, cy + 200), (cx, cy - 200)], NAVY, 0.30, 1.6, (3, 7))
        cur = [v for v, w in est if w > 0.5]
        for m in (2, 1, 0, -1, -2):
            if m not in cur and ks > 0.01:
                fade_group(cr, 0.22 * ks, lambda m=m: orbita3d(cr, cx, cy, self.R_M, math.acos(m / 2), u_e, 1.0, eletron=False))
        for m, w in est:
            if w <= 0.01: continue
            g = 1.5 * self.gs(2)
            fade_group(cr, w, lambda m=m, g=g: orbita3d(cr, cx, cy, self.R_M, math.acos(m / 2), u_e, 1.0, g=g))

    def painel_j(self, cr, t):
        cx, cy = self.XC[3], self.YC
        aj = smooth((t - self.T_J) / 0.8)
        if aj <= 0.01: return
        ksp = smooth((t - self.T_SPL) / self.D_SPL)
        # a órbita: nunca muda; a cada troca de j, só um pulso
        gtr = sum(pulso(t, tv + 0.3, 0.15, 1.0) for tv in self.T_JV)
        def f():
            orbita_estacionaria(cr, cx, cy, 110, C3, 0.95, 4.0, 1.0 + 1.0 * gtr + 3.0 * self.gs(3))
            th = 0.8 + 2 * math.pi * t / per(2)
            pts = [(cx + 110 * math.cos(u), cy - 110 * math.sin(u)) for u in np.linspace(th - 2 * math.pi * 0.24 / per(2), th, 16)]
            rastro_curvo(cr, pts, 1.0, 1.0); electron(cr, *pts[-1], 1.0, 1.0)
            ion(cr, cx, cy, 13)
        fade_group(cr, aj, f)
        # o nível: um só, depois o dubleto
        x0, x1 = cx - 130, cx + 130
        dashed_line(cr, [(cx, cy + 135), (cx, self.YJ - self.DJ - 18)], NAVY, 0.30 * aj, 1.6, (3, 7))
        ys = (self.YJ - self.DJ * ksp, self.YJ + self.DJ * ksp)
        est = estados(t, self.T_JV, (0, 1, 0, 1, 0), d=0.6)
        for i, y in enumerate(ys):
            w = sum(wt for v, wt in est if v == i) if t >= self.T_JV[0] else 0.0
            if w > 0.01: halo_traco(cr, lambda y=y: (cr.move_to(x0, y), cr.line_to(x1, y)), C3, 0.9 * w, 4.5)
            nivel(cr, x0, x1, y, C3, 0.95 * aj, 4.5, 1.0 + 1.5 * pulso(t, self.T_SPL + self.D_SPL, 0.15, 1.0))

    def draw(self, cr, t):
        self._t = t
        # filetes entre os painéis
        for i, x in enumerate((480.0, 960.0, 1440.0)):
            a = smooth((t - (self.T_IN, self.T_IN, self.T_J - 0.4)[i]) / 0.8)
            cr.set_source_rgba(*NAVY, 0.15 * a); cr.rectangle(x - 1, 160, 2, 800); cr.fill()
        for i, (fn, t0) in enumerate(((self.painel_n, self.T_IN + 0.4), (self.painel_l, self.T_IN + 0.4),
                                      (self.painel_m, self.T_IN + 0.4), (self.painel_j, self.T_J))):
            ap = smooth((t - t0 + 0.4) / 0.8) * self._esm(i)
            if i < 3: fade_group(cr, ap, lambda fn=fn: fn(cr, t))
            else: fn(cr, t)
            self.cab(cr, i, t0 - 0.4)


class RotacaoOculta:
    """p18 (inserto, 10 s): o painel j da p16, ampliado e centrado. Em volta do núcleo, uma seta curva dourada,
    tracejada e translúcida, aparece, dá uma volta e some (hipótese vaga, sem vetor e sem ligação com os níveis);
    um "?" dourado fica. O elétron não gira em torno de si (não adiantar o spin)."""
    DUR = 10.0
    CX, CY, R = 960.0, 450.0, 170.0
    YJ, DJ = 830.0, 30.0
    T_ARC, T_GIRA, D_GIRA, T_SAI, T_Q = 1.5, 2.0, 4.0, 6.0, 3.0
    RA = 52.0                                                  # raio da seta oculta

    def __init__(self):
        self.h = Equacao(T("j"), 64)
        self.q = Equacao(T("?", it=False), 72, GOLD)

    def draw(self, cr, t):
        a0 = smooth(t / 0.6)
        cx, cy = self.CX, self.CY
        def f():
            self.h.draw(cr, cx, 170, "c", 1.0)
            orbita_estacionaria(cr, cx, cy, self.R, C3, 0.95, 4.0, 1.0)
            th = 0.8 + 2 * math.pi * t / per(2.6)
            pts = [(cx + self.R * math.cos(u), cy - self.R * math.sin(u)) for u in np.linspace(th - 2 * math.pi * 0.24 / per(2.6), th, 16)]
            rastro_curvo(cr, pts, 1.0, 1.0); electron(cr, *pts[-1], 1.0, 1.0)
            ion(cr, cx, cy, 13)
            x0, x1 = cx - 150, cx + 150
            dashed_line(cr, [(cx, cy + self.R + 25), (cx, self.YJ - self.DJ - 18)], NAVY, 0.30, 1.6, (3, 7))
            for y in (self.YJ - self.DJ, self.YJ + self.DJ): nivel(cr, x0, x1, y, C3, 0.95, 4.5, 1.0)
        fade_group(cr, a0, f)
        # a rotação oculta: arco tracejado de 300° que gira uma volta (anti-horário) e some
        aa = 0.55 * smooth((t - self.T_ARC) / 0.8) * (1 - smooth((t - self.T_SAI) / 1.0))
        if aa > 0.01:
            fi = 2 * math.pi * smooth((t - self.T_GIRA) / self.D_GIRA)
            us = np.linspace(fi, fi + math.radians(300), 60)
            pts = [(cx + self.RA * math.cos(u), cy - self.RA * math.sin(u)) for u in us]
            cr.save(); cr.set_dash([9, 8]); seta_curva(cr, pts, GOLD, aa, 3.5, 16); cr.restore()
        aq = smooth((t - self.T_Q) / 0.6)
        self.q.draw(cr, cx, cy - 108, "c", aq, glow=0.8 + 1.5 * pulso(t, self.T_Q + 0.5, 0.2, 1.2))


class AceitavelInventado(QuatroNumeros):
    """p19 (30 s): emenda no último quadro da p16 (t16 = 41 + t). Nos painéis n, ℓ e m_ℓ, uma marca dourada na
    órbita (raio da n = 3; semieixo menor da elipse ℓ = 0; projeção de L no eixo do campo) e uma seta curva
    tracejada levam o traço geométrico ao número: o cabeçalho pulsa e ganha um ✓. No painel j nada sai da
    órbita: o j pulsa sozinho, a seta da rotação oculta (p18) volta em fantasma, gira e some, e fica um "?"
    dourado, que pulsa de novo nas duas perguntas finais."""
    DUR = 30.0
    T16 = 41.0
    T_MK = (5.0, 7.0, 9.0)
    T_J, T_ARC, T_Q = 11.5, 12.3, 13.0
    T_QP = (19.0, 24.0)
    Y_OK = 880.0

    def __init__(self):
        super().__init__()
        self.q = Equacao(T("?", it=False), 72, GOLD)
        cx, cy = self.XC[0], self.YC; r = 165.0; u = math.radians(40)
        b = self.A_L / 3; xc = self.NL[0] - self.A_L * math.sqrt(1 - 1 / 9)
        ym = self.YC - 110 * math.cos(PHI)
        # (segmento da marca, ponta da marca, controle da seta, ponto de chegada sob o cabeçalho)
        self.marcas = [((cx, cy), (cx + r * math.cos(u), cy - r * math.sin(u)), (cx + 170, 260), (cx + 34, 252)),
                       ((xc, self.YC), (xc, self.YC - b), (xc - 40, 330), (self.XC[1] - 30, 252)),
                       ((self.XC[2] + 20, self.YC), (self.XC[2] + 20, ym), (self.XC[2] + 80, 320), (self.XC[2] + 56, 272))]

    def gs(self, i):
        tl = self._t - self.T16
        if i < 3: return pulso(tl, self.T_MK[i] + 1.4, 0.2, 1.5)
        return pulso(tl, self.T_J, 0.2, 1.5)

    def marca(self, cr, t, i):
        t0 = self.T_MK[i]
        km = smooth((t - t0) / 0.5)
        if km <= 0.01: return
        (x0, y0), (x1, y1), (xc, yc), (x2, y2) = self.marcas[i]
        xe, ye = x0 + (x1 - x0) * km, y0 + (y1 - y0) * km
        g = 1.0 + 2.0 * pulso(t, t0 + 0.5, 0.15, 0.8)
        traco_brilho(cr, lambda: (cr.move_to(x0, y0), cr.line_to(xe, ye)), GOLD, 1.0, 3.5, g)
        cr.arc(xe, ye, 6, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, 1.0); cr.fill()
        ka = smooth((t - t0 - 0.5) / 0.8)
        if ka > 0.01:
            us = np.linspace(0, ka, 40)
            pts = [((1 - u) ** 2 * x1 + 2 * u * (1 - u) * xc + u * u * x2, (1 - u) ** 2 * y1 + 2 * u * (1 - u) * yc + u * u * y2) for u in us]
            cr.save(); cr.set_dash([9, 8]); seta_curva(cr, pts, GOLD, 0.85, 3.5, 16); cr.restore()
        kok = smooth((t - t0 - 1.5) / 0.5)
        if kok > 0.01: certo(cr, self.XC[i], self.Y_OK, kok, 0.7 + 0.3 * kok, 1.0 + 1.5 * pulso(t, t0 + 2.0, 0.15, 1.0))

    def draw(self, cr, t):
        QuatroNumeros.draw(self, cr, self.T16 + t)
        for i in range(3): self.marca(cr, t, i)
        # painel j: a rotação oculta em fantasma e o "?"
        cx, cy = self.XC[3], self.YC
        aa = 0.40 * smooth((t - self.T_ARC) / 0.8) * (1 - smooth((t - 16.0) / 1.0))
        if aa > 0.01:
            fi = 2 * math.pi * smooth((t - self.T_ARC - 0.3) / 3.5)
            us = np.linspace(fi, fi + math.radians(300), 60)
            pts = [(cx + 52 * math.cos(u), cy - 52 * math.sin(u)) for u in us]
            cr.save(); cr.set_dash([9, 8]); seta_curva(cr, pts, GOLD, aa, 3.5, 16); cr.restore()
        aq = smooth((t - self.T_Q) / 0.6)
        gq = 0.8 + 1.5 * pulso(t, self.T_Q + 0.5, 0.2, 1.2) + sum(1.5 * pulso(t, tp, 0.2, 1.2) for tp in self.T_QP)
        self.q.draw(cr, cx, 318, "c", aq, glow=gq)


class Misterio(AceitavelInventado):
    """p31 (10 s, avulsa): o mesmo quadro da p19, com o 4º cabeçalho já como m_s (rótulo da p26/p27). Painéis entram
    sólidos; marcas + ✓ em n, ℓ, m_ℓ comprimidas; o m_s pulsa, a seta fantasma gira em volta do núcleo sem achar
    traço na órbita e some; "?" dourado. O dubleto do painel = os dois valores do 4º número."""
    DUR = 10.0
    T_MK = (1.0, 1.8, 2.6)
    T_J, T_ARC, T_Q = 3.6, 3.6, 5.0
    T_QP = (7.5,)

    def __init__(self):
        super().__init__()
        self.h[3] = Equacao(Idx(T("m"), sub=T("s")), 64)

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 0.8), lambda: QuatroNumeros.draw(self, cr, self.T16 + t))
        for i in range(3): self.marca(cr, t, i)
        cx, cy = self.XC[3], self.YC
        aa = 0.40 * smooth((t - self.T_ARC) / 0.6) * (1 - smooth((t - self.T_ARC - 2.4) / 0.8))
        if aa > 0.01:
            fi = 2 * math.pi * smooth((t - self.T_ARC - 0.2) / 2.6)
            us = np.linspace(fi, fi + math.radians(300), 60)
            pts = [(cx + 52 * math.cos(u), cy - 52 * math.sin(u)) for u in us]
            cr.save(); cr.set_dash([9, 8]); seta_curva(cr, pts, GOLD, aa, 3.5, 16); cr.restore()
        aq = smooth((t - self.T_Q) / 0.6)
        gq = 0.8 + 1.5 * pulso(t, self.T_Q + 0.5, 0.2, 1.2) + sum(1.5 * pulso(t, tp, 0.2, 1.2) for tp in self.T_QP)
        self.q.draw(cr, cx, 318, "c", aq, glow=gq)


MODOS = {"quatro_numeros": QuatroNumeros, "rotacao_oculta": RotacaoOculta, "aceitavel_inventado": AceitavelInventado,
         "misterio": Misterio}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
