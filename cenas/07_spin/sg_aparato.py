"""Vídeo 10 (spin), Stern–Gerlach, parte 1 (17 s): o aparato e o átomo como ímã. Sem texto. Fundo branco.
Referência de montagem: figura do OpenStax (forno, colimador, ímã com polo S em lâmina e polo N com sulco, placa).

    0,2–2,8   o aparato se monta (forno, colimador, ímã N, ímã S + culatra, placa), câmera em órbita lenta.
    2,9–3,4   a fenda do forno acende; 3,4–7,0 a fita avança, atravessa o colimador e, dentro do ímã, se divide
              em duas; 7,0–8,8 as duas marcas ("lábios") aparecem na placa.
    9,2       as marcas pulsam em dourado ("caráter quântico").
    11,0–12,8 lupa no feixe, entre o colimador e o ímã: zoom contínuo até os átomos de prata ("imagine os átomos…").
    12,6–15,0 o átomo central vira um ímã de barra (N navy, S azul-claro) com suas linhas de campo; os vizinhos
              também viram pequenos ímãs (13,2), com orientações ao acaso.
    14,7/15,4 pulso no polo N / no polo S ("com polos norte e sul"); 16,4–17 quadro parado = 1º quadro da spin_04.

Geometria: ímã de 600 px ao longo do feixe; corte em C (culatra do lado de trás): polo S em cima com lâmina (ponta em
z = 24), polo N embaixo com sulco (y = ±28, fundo em z = −100); feixe em z = −8, logo abaixo da lâmina.
Deflexão: parábola no ímã + reta depois, ±50 px na placa × f(y) = 1 − 0,45 (y/22)² (mais forte sob a lâmina: os
"lábios"). Exagero: deflexão ~10³× (real ≈ 0,2 mm); voo livre até a placa (no original a placa ficava na saída).
Uso:
    .venv/bin/python cenas/07_spin/sg_aparato.py renders/07_spin/spin_03_sg_aparato.mp4
    .venv/bin/python cenas/07_spin/sg_aparato.py previews/sga --frames 3,12,21
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr",): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group

# ------------------------------------------------------------------ materiais (aço azulado, da família navy)
ACO_S = hexc("#e2ebf3"); ACO_N = hexc("#9db3c7"); FORNO_C = hexc("#d9e4ee"); COLIM_C = hexc("#e4ecf2")
VIDRO = hexc("#bfe3f1"); FEIXE = TEAL; BRILHO_FENDA = hexc("#7fcdea"); PRATA_ESC = hexc("#6f8394"); POLO_S = hexc("#b7e3f3")
LUZ = np.array([-0.25, -0.45, 0.86]); LUZ = LUZ / np.linalg.norm(LUZ)

# ------------------------------------------------------------------ geometria (x = feixe, y = transversal, z = vertical)
ZC = -8.0                                   # altura do feixe
W = 22.0                                    # meia largura da fita
XO0, XO1 = -960.0, -870.0                   # forno
XC0, XC1 = -760.0, -752.0                   # colimador
XI0, XI1 = -300.0, 300.0                    # ímã
XP0, XP1 = 640.0, 648.0                     # placa
D = 50.0                                    # deflexão na placa (exagerada)
K = 0.5 * (XI1 - XI0) ** 2 + (XI1 - XI0) * (XP0 - XI1)
V_F = 420.0                                 # avanço da frente do feixe (px/s)
T_F = 3.4


def f_y(y): return 1 - 0.45 * (np.asarray(y) / W) ** 2


def z_def(x):
    s = np.clip(np.asarray(x, float) - XI0, 0, None); L = XI1 - XI0
    return D * (0.5 * np.minimum(s, L) ** 2 + L * np.clip(np.asarray(x, float) - XI1, 0, None)) / K


def rect(y0, y1, z0, z1): return [(y0, z0), (y1, z0), (y1, z1), (y0, z1)]


# peças: (grupo, x0, x1, polígono (y, z) anti-horário, cor, sombreado interno)
PECAS = [
    ("forno", XO0, XO1, rect(-48, 48, ZC - 48, ZC + 44), FORNO_C, False),
    ("colim", XC0, XC1, rect(-88, 88, -100, 86), COLIM_C, False),
    # cada polo é uma peça só (seção em C, anti-horária em (y, z)): N com sulco, S com chanfro e lâmina
    ("imaN", XI0, XI1, [(-110, -180), (120, -180), (120, 0), (80, 0), (80, -60), (28, -60), (28, -100),
                        (-28, -100), (-28, -60), (-110, -60)], ACO_N, True),
    ("imaS", XI0, XI1, [(-110, 176), (-110, 112), (-42, 70), (0, 24), (42, 70), (80, 70), (80, 0), (120, 0),
                        (120, 176)], ACO_S, True),
    ("placa", XP0, XP1, rect(-120, 120, -150, 134), VIDRO, False),
]
T_GRUPO = {"forno": 0.2, "colim": 0.6, "imaN": 1.0, "imaS": 1.4, "placa": 1.9}


# ------------------------------------------------------------------ utilidades
def kf(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t < t1: return v0 + (v1 - v0) * (smooth((t - t0) / (t1 - t0)) if t1 > t0 else 1.0)
    return pts[-1][1]


def mix(c1, c2, k): return tuple(c1[i] + (c2[i] - c1[i]) * k for i in range(3))


def esc(c, f): return tuple(min(1.0, max(0.0, v * f)) for v in c)


class Proj:
    def __init__(self, psi, phi, s, c):
        self.cp, self.sp, self.cf, self.sf = math.cos(psi), math.sin(psi), math.cos(phi), math.sin(phi)
        self.s = s; self.c = np.array(c, float)
        self.vd = np.array([self.sp * self.cf, self.cp * self.cf, -self.sf])

    def __call__(self, p):
        q = np.asarray(p, float) - self.c
        x, y, z = q[..., 0], q[..., 1], q[..., 2]
        X = x * self.cp - y * self.sp; y1 = x * self.sp + y * self.cp
        return 960 + self.s * X, 540 - self.s * (z * self.cf + y1 * self.sf), y1 * self.cf - z * self.sf


def camera(t):
    k = t / 17.0
    psi = math.radians(-47 + 15 * k); phi = math.radians(25 - 3 * k); s = 0.97 + 0.06 * smooth(k)
    return Proj(psi, phi, s, (-150.0, 0.0, 62.0))


def ima_barra(cr, xs, ys, xn, yn, w, a=1.0, sombra=False, glow_n=0.0, glow_s=0.0):
    """Ímã de barra de S (xs, ys) a N (xn, yn): metade N navy, metade S azul-claro com borda navy."""
    if a <= 0.01: return
    b = max(1.0, 0.09 * w); xm, ym = (xs + xn) / 2, (ys + yn) / 2
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if sombra:
        cr.move_to(xs + 3, ys + 4); cr.line_to(xn + 3, yn + 4); cr.set_source_rgba(*SHADOW, 0.22 * a); cr.set_line_width(w); cr.stroke()
    for g, (x0, y0) in ((glow_n, (xn, yn)), (glow_s, (xs, ys))):
        if g > 0.01:
            for k_, al in ((3.2, 0.10), (2.0, 0.22)):
                cr.move_to(x0, y0); cr.line_to(xm, ym); cr.set_source_rgba(*GOLD, a * al * min(g, 1.5)); cr.set_line_width(w * k_); cr.stroke()
    cr.move_to(xs, ys); cr.line_to(xn, yn); cr.set_source_rgba(*NAVY, a); cr.set_line_width(w); cr.stroke()
    L = math.hypot(xn - xs, yn - ys)
    if w - 2 * b > 0.5 and L > 1e-3:
        cr.move_to(xs, ys); cr.line_to(xm, ym); cr.set_source_rgba(*POLO_S, a); cr.set_line_width(w - 2 * b); cr.stroke()
        if L > w * 0.5:
            ux, uy = (xn - xs) / L, (yn - ys) / L; h = (w - 2 * b) / 2
            cr.move_to(xm - uy * h, ym + ux * h); cr.line_to(xm + uy * h, ym - ux * h)
            cr.line_to(xm + uy * h + ux * h, ym - ux * h + uy * h); cr.line_to(xm - uy * h + ux * h, ym + ux * h + uy * h)
            cr.close_path(); cr.set_source_rgba(*NAVY, a); cr.fill()


# ------------------------------------------------------------------ cena
class Aparato:
    DUR = 17.0
    LUPA_P = (-560.0, 0.0, ZC)              # ponto do feixe ampliado
    CL, RL = (1475.0, 262.0), 196.0          # lupa grande (tela)
    T_LUPA, R1 = 11.0, 30.0                  # abertura da lupa; raio do círculo pequeno

    def camera(self, t): return camera(t)

    def t_montagem(self, t): return t        # relógio da montagem e do brilho do forno

    def a_grupo(self, grupo, t): return 1.0  # opacidade extra de cada grupo (usada nas partes seguintes)

    def pos_ima(self, cr, P, t): pass        # desenhado logo depois do ímã (linhas de campo na face)

    def __init__(self):
        rng = np.random.default_rng(3)
        n = 130
        self.sp_u = rng.uniform(0, 1, n); self.sp_y = rng.uniform(-W * 0.9, W * 0.9, n)
        self.sp_s = np.where(rng.uniform(0, 1, n) < 0.5, 1.0, -1.0)
        self.L_TOT = XP0 - XO1
        # átomos na lupa (coordenadas do quadro ampliado)
        m = 11
        self.at_x0 = rng.uniform(-260, 260, m); self.at_y = rng.uniform(-120, 120, m)
        self.at_ang = rng.uniform(0, 2 * math.pi, m)
        keep = np.hypot(self.at_x0, self.at_y) > 95
        self.at_x0, self.at_y, self.at_ang = self.at_x0[keep], self.at_y[keep], self.at_ang[keep]

    # -------------------------------------------------------------- sólidos
    def peca(self, cr, P, x0, x1, poly, cor, interno, dz):
        faces = [([(x0, y, z + dz) for y, z in poly], (-1.0, 0.0, 0.0)), ([(x1, y, z + dz) for y, z in poly], (1.0, 0.0, 0.0))]
        n = len(poly)
        for i in range(n):
            (ya, za), (yb, zb) = poly[i], poly[(i + 1) % n]
            L = math.hypot(yb - ya, zb - za)
            faces.append(([(x0, ya, za + dz), (x0, yb, zb + dz), (x1, yb, zb + dz), (x1, ya, za + dz)],
                          (0.0, (zb - za) / L, -(yb - ya) / L)))
        vis = []
        for pts, nrm in faces:
            if np.dot(nrm, P.vd) >= -1e-6: continue
            X, Y, d = P(np.array(pts))
            vis.append((d.mean(), X, Y, nrm, np.array(pts)))
        vis.sort(key=lambda v: -v[0])
        for _, X, Y, nrm, pts in vis:
            l = float(np.dot(nrm, LUZ))
            f = 0.80 + 0.22 * max(l, 0.0) - 0.06 * max(-l, 0.0)
            cz = pts[:, 2].mean() - dz; cy = pts[:, 1].mean()
            if interno and -100 < cz < 70 and nrm[0] == 0 and abs(cy) < 100: f *= 0.84
            c = esc(cor, f)
            g = cairo.LinearGradient(0, Y.min(), 0, Y.max())
            g.add_color_stop_rgb(0, *esc(c, 1.03)); g.add_color_stop_rgb(1, *esc(c, 0.96))
            cr.move_to(X[0], Y[0])
            for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
            cr.close_path(); cr.set_source(g); cr.fill_preserve()
            cr.set_source_rgba(*esc(cor, 0.62), 0.9); cr.set_line_width(1.1); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

    def fenda(self, cr, P, x, dz, a_brilho=0.0):
        X, Y, _ = P(np.array([(x + 0.5, -24, ZC - 3 + dz), (x + 0.5, 24, ZC - 3 + dz), (x + 0.5, 24, ZC + 3 + dz), (x + 0.5, -24, ZC + 3 + dz)]))
        cr.move_to(X[0], Y[0])
        for xx, yy in zip(X[1:], Y[1:]): cr.line_to(xx, yy)
        cr.close_path(); cr.set_source_rgba(*esc(NAVY, 0.8), 0.85); cr.fill()
        if a_brilho > 0.01:
            cx, cy = X.mean(), Y.mean()
            brilho(cr, cx, cy, 70 * P.s, BRILHO_FENDA, a_brilho)

    # -------------------------------------------------------------- feixe
    def xf(self, t): return XO1 + V_F * (t - T_F)

    def fita(self, cr, P, xa, xb, sg, al):
        """Fita de xa a xb como um polígono único (sg = 0: fita única; ±1: ramo); espessura no lado da frente."""
        if xb <= xa + 0.5: return
        xs = np.linspace(xa, xb, 40)
        def zz(x, y): return ZC + (sg * z_def(x) * f_y(y) if sg else np.zeros_like(np.asarray(x, float)))
        ida = np.stack([xs, np.full(40, -W), zz(xs, -W) + 2.5], -1)
        fim = np.array([(xb, 0.0, float(zz(xb, 0.0)) + 2.5)])
        volta = np.stack([xs[::-1], np.full(40, W), zz(xs[::-1], W) + 2.5], -1)
        ini = np.array([(xa, 0.0, float(zz(xa, 0.0)) + 2.5)])
        X, Y, _ = P(np.vstack([ida, fim, volta, ini]))
        cr.move_to(X[0], Y[0])
        for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
        cr.close_path(); cr.set_source_rgba(*FEIXE, al); cr.fill()
        baixo = np.stack([xs[::-1], np.full(40, -W), zz(xs[::-1], -W) - 2.5], -1)
        X, Y, _ = P(np.vstack([ida, baixo]))
        cr.move_to(X[0], Y[0])
        for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
        cr.close_path(); cr.set_source_rgba(*BLUES[1], al); cr.fill()

    def faiscas(self, cr, P, t, xa, xb, sg, al):
        xs = XO1 + ((self.sp_u + t * 0.35) % 1.0) * self.L_TOT
        m = (xs >= xa) & (xs < xb) & (xs < self.xf(t))
        if sg: m &= self.sp_s == sg
        if not m.any(): return
        x = xs[m]; y = self.sp_y[m]
        z = ZC + 3.0 + (sg * z_def(x) * f_y(y) if sg else np.zeros_like(x))
        X, Y, _ = P(np.stack([x, y, z], -1))
        r = 1.5 * P.s
        for a_, b_ in zip(X, Y): cr.new_sub_path(); cr.arc(a_, b_, r, 0, 2 * math.pi)
        cr.set_source_rgba(1, 1, 1, 0.55 * al); cr.fill()

    # -------------------------------------------------------------- placa: marcas
    def marcas(self, cr, P, t, dz):
        k = smooth((t - (T_F + self.L_TOT / V_F)) / 1.8)
        if k <= 0.01: return
        yy = np.linspace(-W, W, 40)
        g = pulso(t, 9.2, 0.35, 1.8)
        for sg in (1, -1):
            pts = np.stack([np.full(40, XP0 - 0.5), yy, ZC + sg * D * f_y(yy) + dz], -1)
            X, Y, _ = P(pts)
            def b(X=X, Y=Y):
                cr.move_to(X[0], Y[0])
                for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
            if g > 0.01: halo_traco(cr, b, GOLD, min(1.0, g), 9.0)
            cr.new_path(); b(); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.set_source_rgba(*NAVY, 0.85 * k); cr.set_line_width(8.0 * P.s); cr.stroke()

    # -------------------------------------------------------------- lupa
    def lupa(self, cr, P, t):
        a0 = smooth((t - self.T_LUPA) / 0.5)
        if a0 <= 0.01: return
        p, q, _ = P(np.array(self.LUPA_P))
        r1 = self.R1
        cx, cy = self.CL
        kr = smooth((t - self.T_LUPA - 0.2) / 0.7)
        r2 = self.RL * (0.25 + 0.75 * kr)
        # círculo pequeno no feixe
        cr.arc(p, q, r1, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, a0); cr.set_line_width(3); cr.stroke()
        if kr <= 0.01: return
        x2, y2 = p + (cx - p) * kr, q + (cy - q) * kr
        d = math.hypot(x2 - p, y2 - q)
        if d > r2 - r1 + 1:
            a = math.atan2(y2 - q, x2 - p); b = math.acos(max(-1.0, min(1.0, (r1 - r2) / d)))
            for s_ in (1, -1):
                u = a + s_ * b
                cr.move_to(p + r1 * math.cos(u), q + r1 * math.sin(u)); cr.line_to(x2 + r2 * math.cos(u), y2 + r2 * math.sin(u))
                cr.set_source_rgba(*NAVY, 0.22 * kr); cr.set_line_width(1.6); cr.stroke()
        cr.arc(x2 + 4, y2 + 6, r2, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22 * kr); cr.fill()
        cr.arc(x2, y2, r2, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 1); cr.fill()
        cr.save(); cr.arc(x2, y2, r2 - 2, 0, 2 * math.pi); cr.clip()
        self.dentro(cr, t, x2, y2, r2, kr)
        cr.restore()
        cr.arc(x2, y2, r2, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, kr); cr.set_line_width(4); cr.stroke()

    def esfera(self, cr, x, y, r, a=1.0):
        cr.arc(x + 0.12 * r, y + 0.18 * r, r, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22 * a); cr.fill()
        g = cairo.RadialGradient(x - 0.38 * r, y - 0.42 * r, 0.05 * r, x, y, r)
        g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.45, *ACO_N, a); g.add_color_stop_rgba(1, *PRATA_ESC, a)
        cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(g); cr.fill()

    def dentro(self, cr, t, cx, cy, R, kr):
        M = 0.22 + 0.78 * smooth((t - 11.4) / 1.4)          # zoom contínuo
        # o feixe ampliado: faixa translúcida
        g = cairo.LinearGradient(0, cy - 150 * M, 0, cy + 150 * M)
        for o, al in ((0, 0), (0.25, 0.11), (0.75, 0.11), (1, 0)): g.add_color_stop_rgba(o, *FEIXE, al * kr)
        cr.rectangle(cx - R, cy - 150 * M, 2 * R, 300 * M); cr.set_source(g); cr.fill()
        kb = smooth((t - 12.6) / 1.0)                       # átomo central -> ímã
        ko = smooth((t - 13.2) / 0.8)                       # vizinhos -> ímãs
        # vizinhos passando (movimento ao longo do feixe)
        for x0, y0, ang in zip(self.at_x0, self.at_y, self.at_ang):
            x = ((x0 + 70 * (t + 7.0) + 300) % 600) - 300     # fase da deriva = a do 1º quadro da spin_04
            px, py = cx + M * x, cy + M * y0
            r = 15 * M
            if ko < 0.999: self.esfera(cr, px, py, r, kr * (1 - ko))
            if ko > 0.01:
                L = 30 * M * ko; w = 9 * M * ko
                ima_barra(cr, px - L / 2 * math.cos(ang), py + L / 2 * math.sin(ang), px + L / 2 * math.cos(ang), py - L / 2 * math.sin(ang), w, kr)
        # átomo central
        rc = 26 * M
        if kb < 0.999: self.esfera(cr, cx, cy, rc, kr * (1 - kb))
        if kb > 0.01:
            L = 150 * kb; w = 40 * kb
            gN = 1.6 * pulso(t, 14.7, 0.25, 1.0); gS = 1.6 * pulso(t, 15.4, 0.25, 1.0)
            self.dipolo(cr, cx, cy, L / 2, w, smooth((t - 13.6) / 1.4), kb)
            ima_barra(cr, cx - L / 2, cy, cx + L / 2, cy, w, kr, sombra=True, glow_n=gN, glow_s=gS)

    def dipolo(self, cr, cx, cy, hl, w, frac, a):
        if a <= 0.01 or frac <= 0 or hl < 5: return
        N, S = np.array([cx + hl, cy]), np.array([cx - hl, cy])
        def campo(p):
            r1, r2 = p - N, p - S
            return r1 / np.linalg.norm(r1) ** 3 - r2 / np.linalg.norm(r2) ** 3
        for ang in (60.0, 88.0, 118.0, 148.0):
            for sg in (1, -1):
                a0 = math.radians(ang)
                p = N + 5 * np.array([math.cos(a0), -sg * math.sin(a0)])
                pts = [p.copy()]
                for _ in range(900):
                    e = campo(p); e = e / np.linalg.norm(e)
                    pm = p + 1.2 * e; em = campo(pm); em = em / np.linalg.norm(em)
                    p = p + 2.4 * em; pts.append(p.copy())
                    if np.linalg.norm(p - S) < 6: break
                pts = np.array(pts)
                dd = np.hypot(np.clip(np.abs(pts[:, 0] - cx) - hl, 0, None), pts[:, 1] - cy)
                idx = np.nonzero(dd > w / 2 + 7)[0]
                if len(idx) < 3: continue
                run = max(np.split(idx, np.nonzero(np.diff(idx) > 1)[0] + 1), key=len)
                n = max(2, int(len(run) * frac))
                q = pts[run[:n]]
                cr.move_to(*q[0])
                for xy in q[1:]: cr.line_to(*xy)
                cr.set_source_rgba(*NAVY, 0.34 * a); cr.set_line_width(1.8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
                if frac > 0.6:
                    j = run[int(np.argmin(sg * pts[run, 1]))]
                    xm, ym = pts[j]
                    cr.move_to(xm - 8, ym); cr.line_to(xm + 5, ym - 6); cr.line_to(xm + 5, ym + 6); cr.close_path()
                    cr.set_source_rgba(*NAVY, 0.5 * a * smooth((frac - 0.6) / 0.3)); cr.fill()

    # -------------------------------------------------------------- quadro
    def feixe(self, cr, P, t, xa, xb):
        xb = min(xb, self.xf(t))
        if xb <= xa: return
        a1 = 1 - (1 - 0.8) ** 0.5                      # alfa de cada ramo (os dois somam o alfa da fita única)
        if xa < XI0:
            self.fita(cr, P, xa, min(xb, XI0), 0, 0.8); self.faiscas(cr, P, t, xa, min(xb, XI0), 0, 1.0)
        if xb > XI0:
            x0 = max(xa, XI0)
            for sg in (1, -1): self.fita(cr, P, x0, xb, sg, a1)
            for sg in (1, -1): self.faiscas(cr, P, t, x0, xb, sg, 1.0)

    def draw(self, cr, t):
        P = self.camera(t); tm = self.t_montagem(t)
        def peca(item):
            grupo, x0, x1, poly, cor, interno = item
            k = smooth((tm - T_GRUPO[grupo]) / 0.9)
            if k <= 0.01: return
            dz = 60 * (1 - k)
            al = k * (0.78 if grupo in ("placa", "colim") else 1.0) * self.a_grupo(grupo, t)
            if al <= 0.01: return
            def f():
                self.peca(cr, P, x0, x1, poly, cor, interno, dz)
                if grupo == "forno": self.fenda(cr, P, XO1, dz, kf(tm, [(2.9, 0.0), (3.4, 0.9)]))
                if grupo == "colim": self.fenda(cr, P, XC1, dz)
            fade_group(cr, al, f)
        por = {g: [p for p in PECAS if p[0] == g] for g in T_GRUPO}
        # ordem fixa (vale para a faixa de câmeras usada): forno, feixe atrás do colimador, colimador, ímã, feixe, placa
        for it in por["forno"]: peca(it)
        self.feixe(cr, P, t, XO1, XC0)
        for it in por["colim"]: peca(it)
        pecas_ima = por["imaN"] + por["imaS"]
        def prof(it):
            cyz = np.mean(it[3], axis=0); return float(P(((it[1] + it[2]) / 2, cyz[0], cyz[1]))[2])
        for it in sorted(pecas_ima, key=lambda it: -prof(it)): peca(it)
        self.pos_ima(cr, P, t)
        self.feixe(cr, P, t, XC0, XP0)
        for it in por["placa"]: peca(it)
        kp = smooth((tm - T_GRUPO["placa"]) / 0.9)
        self.marcas(cr, P, t, 60 * (1 - kp))
        self.lupa(cr, P, t)


if __name__ == "__main__":
    out = sys.argv[1]
    st = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Aparato(), out, st)
