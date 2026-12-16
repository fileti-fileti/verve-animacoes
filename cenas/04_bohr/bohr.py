"""Modelo de Bohr (1913) — instabilidade clássica, 1º postulado, órbitas permitidas, estabilidade.

Uso (da raiz do repo):
    .venv/bin/python cenas/04_bohr/bohr.py colapso|sem_radiacao|orbitas_permitidas|estabilidade out.mp4
    .venv/bin/python cenas/04_bohr/bohr.py colapso previews/bohr_colapso --frames 3,9,12.5

Física:
- Colapso clássico (Larmor, órbita circular adiabática): r(t) = r0 (1 - t/tau)^(1/3),
  omega = omega0 (r0/r)^(3/2)  ->  theta(t) = 2 tau omega0 (1 - sqrt(1 - t/tau)).
  Tempo real ~1.6e-11 s (r0 = a0); aqui tau = 7-8 s.
- Frequência emitida = frequência orbital: uma frente por volta, lambda = C T (C = velocidade das frentes na tela,
  ilustrativa: o lambda real é ~137 x 2 pi r, muito maior que o átomo). Potência ~ r^-4 (comprimida na opacidade).
- Bohr: r_n ∝ n^2, T ∝ r^(3/2) (Kepler; T_n ∝ n^3).
"""
import sys, math
import numpy as np
import cairo
from estilo import *

C_FR = 260.0          # velocidade das frentes na tela (px/s), ilustrativa


def fade_group(cr, a, fn):
    """Desenha fn() num grupo e aplica opacidade a (fade-in/out global)."""
    if a <= 0.005: return
    if a >= 0.999: fn(); return
    cr.push_group(); fn(); cr.pop_group_to_source(); cr.paint_with_alpha(a)


def seta_acel(cr, x, y, cx, cy, r, a):
    """Aceleração centrípeta: seta dourada do elétron para o núcleo."""
    L = min(64.0, r - R_ION - R_E - 14)
    a *= smooth((L - 18) / 14)
    if a <= 0.01: return
    ux, uy = (cx - x) / r, (cy - y) / r
    x0, y0 = x + ux * (R_E + 4), y + uy * (R_E + 4)
    arrow(cr, x0, y0, x0 + ux * L, y0 + uy * L, GOLD, a, 3.5, 15)


class AtomoClassico:
    """Rutherford: elétron em órbita circular que, a partir de t_on, irradia e cai em espiral."""

    def __init__(self, cx, cy, r0, T0, t_on, tau, rmax, th0=math.pi / 2):
        self.cx, self.cy, self.r0, self.t_on, self.tau, self.rmax, self.th0 = cx, cy, r0, t_on, tau, rmax, th0
        self.w0 = 2 * math.pi / T0
        self.r_end = R_ION + R_E - 2                     # elétron toca o núcleo
        self.s_end = tau * (1 - (self.r_end / r0) ** 3)
        self.t_end = t_on + self.s_end
        self.thmax = 2 * tau * self.w0                   # theta_rel assintótico
        self.th_end = self.threl(self.s_end)
        # uma frente por volta (theta_rel = 2 pi k)
        self.nasc = []
        k = 0
        while True:
            x = 2 * math.pi * k / self.thmax
            if x >= 1: break
            s = tau * (1 - (1 - x) ** 2)
            if s > self.s_end: break
            r = self.r_of(x * self.thmax)
            self.nasc.append((t_on + s, r, min(1.0, math.log(r0 / r) / math.log(4))))
            k += 1

    def threl(self, s): return self.thmax * (1 - math.sqrt(1 - s / self.tau))

    def r_of(self, threl):
        if threl <= 0: return self.r0
        return self.r0 * (1 - threl / self.thmax) ** (2 / 3)

    def theta_rel(self, t):
        """Ângulo relativo ao início do colapso (negativo antes de t_on)."""
        if t < self.t_on: return self.w0 * (t - self.t_on)
        return self.threl(min(t - self.t_on, self.s_end))

    def xy(self, threl):
        r = self.r_of(threl); th = self.th0 + threl
        return self.cx + r * math.cos(th), self.cy - r * math.sin(th)

    def draw(self, cr, t, seta_a=0.0, orb_a=0.42):
        cx, cy = self.cx, self.cy
        frentes(cr, cx, cy, t, self.nasc, C_FR, self.rmax)
        # órbita inicial (referência) esmaece durante a queda
        orbita(cr, cx, cy, self.r0, orb_a * (1 - 0.55 * smooth((t - self.t_on) / 3)))
        tr = self.theta_rel(t)
        if tr > 0:
            pts = [self.xy(u) for u in np.append(np.arange(0, tr, 0.04), tr)]
            trajetoria(cr, pts, 0.12, 1.4)
        ion(cr, cx, cy)
        dt = t - self.t_end
        if dt < 0:
            # rastro: últimos 0.24 s, limitado a 1.5 rad para não virar um anel quando a órbita acelera
            span = min(tr - self.theta_rel(t - 0.24), 1.5)
            us = np.linspace(tr - span, tr, 14)
            rastro_curvo(cr, [self.xy(u) for u in us])
            x, y = self.xy(tr)
            seta_acel(cr, x, y, cx, cy, self.r_of(tr), seta_a)
            electron(cr, x, y)
        else:
            flash(cr, cx, cy, dt, NAVY, 40, 0.5)
            k = smooth(dt / 0.18)
            if k < 1:
                x, y = self.xy(self.th_end)
                electron(cr, x, y, 1 - k, 1 - 0.6 * k)


class AtomoBohr:
    """Elétron em órbita estacionária: sem emissão, raio constante."""

    def __init__(self, cx, cy, r, T, th0=math.pi / 2):
        self.cx, self.cy, self.r, self.w, self.th0 = cx, cy, r, 2 * math.pi / T, th0

    def xy(self, t):
        th = self.th0 + self.w * t
        return self.cx + self.r * math.cos(th), self.cy - self.r * math.sin(th)

    def draw(self, cr, t, seta_a=0.0, orb_a=0.42, nucleo=True):
        orbita(cr, self.cx, self.cy, self.r, orb_a)
        if nucleo: ion(cr, self.cx, self.cy)
        rastro_curvo(cr, [self.xy(u) for u in np.linspace(t - 0.24, t, 14)])
        x, y = self.xy(t)
        seta_acel(cr, x, y, self.cx, self.cy, self.r, seta_a)
        electron(cr, x, y)


def painel(cr, x0, fn):
    cr.save(); cr.rectangle(x0, 0, 960, H); cr.clip(); fn(); cr.restore()


def divisor(cr):
    cr.move_to(960, 140); cr.line_to(960, H - 140)
    cr.set_source_rgba(*NAVY, 0.15); cr.set_line_width(2); cr.stroke()


# ------------------------------------------------------------------ 1. colapso clássico
class Colapso:
    DUR = 17.0
    T_SETA, T_ON = 3.0, 5.0

    def __init__(self):
        self.a = AtomoClassico(960, 540, 330, 1.5, self.T_ON, 8.0, 1050)

    def draw(self, cr, t):
        sa = smooth((t - self.T_SETA) / 1.0) * (1 - smooth((t - self.a.t_end + 0.6) / 0.4))
        fade_group(cr, smooth(t / 0.8), lambda: self.a.draw(cr, t, sa))


# ------------------------------------------------------------------ 2. 1º postulado: não irradia
class SemRadiacao:
    DUR = 17.0
    T_SETA, T_ON = 3.0, 5.0
    R0, T0 = 230, 1.5

    def __init__(self):
        self.cl = AtomoClassico(480, 540, self.R0, self.T0, self.T_ON, 8.0, 720)
        self.bo = AtomoBohr(1440, 540, self.R0, self.T0)

    def draw(self, cr, t):
        def f():
            sa = smooth((t - self.T_SETA) / 1.0)
            painel(cr, 0, lambda: self.cl.draw(cr, t, sa * (1 - smooth((t - self.cl.t_end + 0.6) / 0.4))))
            painel(cr, 960, lambda: self.bo.draw(cr, t, sa))
            divisor(cr)
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 3. órbitas permitidas
class OrbitasPermitidas:
    DUR = 16.0
    CX, CY = 960, 540
    RN = [50.0, 200.0, 450.0]                      # r_n ∝ n^2
    T2 = 2.0                                       # período em r = 200 (n = 2)
    KEYS = [(1.0, 320.0), (2.8, 110.0), (4.9, 430.0), (7.0, 200.0)]
    T_MORPH = 7.0

    def __init__(self):
        self.cont = [50 + 12.5 * k for k in range(35)]         # 50 ... 475 px (contém 200 e 450)
        dt = 1 / 600
        ts = np.arange(0, self.DUR + 0.5, dt)
        rs = np.array([self.radius(x) for x in ts])
        w = 2 * math.pi / (self.T2 * (rs / 200) ** 1.5)
        self.ts, self.rs = ts, rs
        self.th = math.pi / 2 + np.concatenate([[0], np.cumsum(w[:-1] * dt)])

    def radius(self, t):
        K = self.KEYS
        if t <= K[0][0]: return K[0][1]
        for (t0, r0), (t1, r1) in zip(K, K[1:]):
            if t <= t1: return r0 + (r1 - r0) * smooth((t - t0) / (t1 - t0))
        return K[-1][1]

    def xy(self, t):
        i = min(int(t * 600), len(self.ts) - 1)
        r, th = self.rs[i], self.th[i]
        return self.CX + r * math.cos(th), self.CY - r * math.sin(th)

    def draw(self, cr, t):
        def f():
            m = smooth((t - self.T_MORPH) / 1.6)
            cin = smooth((t - 1.0) / 1.0) * (1 - m)
            for r in self.cont:
                if r in self.RN: continue
                orbita(cr, self.CX, self.CY, r, 0.13 * cin, 1.4, None)
            for r in self.RN:      # permitidas: do contínuo tênue para a órbita padrão
                orbita(cr, self.CX, self.CY, r, 0.13 * cin * (1 - m), 1.4, None)
                orbita(cr, self.CX, self.CY, r, 0.42 * m)
            ion(cr, self.CX, self.CY)
            rastro_curvo(cr, [self.xy(max(u, 0)) for u in np.linspace(t - 0.24, t, 14)])
            electron(cr, *self.xy(t))
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 4. síntese: estabilidade
class Estabilidade:
    DUR = 14.0
    RN = [42.0, 168.0, 378.0]
    T0, T_ON = 1.6, 3.0

    def __init__(self):
        self.cl = AtomoClassico(480, 540, self.RN[1], self.T0, self.T_ON, 7.0, 640)
        self.bo = AtomoBohr(1440, 540, self.RN[1], self.T0)

    def draw(self, cr, t):
        def esq():
            self.cl.draw(cr, t, 0.0)
        def dir_():
            for r in self.RN: orbita(cr, 1440, 540, r)
            self.bo.draw(cr, t, 0.0, 0.0)
        def f():
            painel(cr, 0, esq); painel(cr, 960, dir_); divisor(cr)
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 5. órbitas estacionárias
class OrbitasEstacionarias:
    """Define órbita estacionária: entre todas as órbitas possíveis (contínuo fino), o elétron só ocupa
    as estacionárias n = 1, 2, 3 (r_n = 42 n^2). Some de uma e reaparece na vizinha (o salto não é mostrado
    nem explicado aqui; vem no trecho seguinte do roteiro)."""
    DUR = 19.0
    CX, CY = 960.0, 540.0
    RN = {1: 42.0, 2: 168.0, 3: 378.0}
    T2 = 2.4                                      # período em n = 2; Kepler T ∝ r^1.5 (T_n ∝ n^3)
    FO, GAP = 0.4, 0.2                            # fade-out/in e intervalo vazio entre estados
    SLOTS = [(2, 0.0, 4.0), (3, 4.6, 7.8), (2, 8.4, 11.4), (1, 12.0, 14.8), (2, 15.4, 99.0)]

    def __init__(self):
        exc = list(self.RN.values())
        self.cont = [r for r in (55 + 12.5 * k for k in range(34)) if min(abs(r - s) for s in exc) > 6]

    def draw(self, cr, t):
        def f():
            for r in self.cont: orbita(cr, self.CX, self.CY, r, 0.13, 1.4, None)
            for r in self.RN.values(): orbita(cr, self.CX, self.CY, r, 0.9, 2.8)
            ion(cr, self.CX, self.CY)
            for i, (n, t0, t1) in enumerate(self.SLOTS):
                if not (t0 <= t <= t1): continue
                fin = 1.0 if i == 0 else smooth((t - t0) / self.FO)
                fout = 1 - smooth((t - (t1 - self.FO)) / self.FO)
                a = fin * fout
                s = 0.6 + 0.4 * fin                       # reaparece com leve crescimento
                r = self.RN[n]; w = 2 * math.pi / (self.T2 * (r / 168.0) ** 1.5)
                th0 = math.pi / 2 + 2.3 * i
                th = th0 + w * (t - t0)
                xy = lambda u: (self.CX + r * math.cos(u), self.CY - r * math.sin(u))
                span = min(0.24 * w, 1.5, w * (t - t0))
                rastro_curvo(cr, [xy(u) for u in np.linspace(th - span, th, 14)], a, s)
                electron(cr, *xy(th), a, s)
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 5a. argumento circular: a órbita como laço
class ArgumentoCircular:
    """Continua do quadro final de 'estacionarias' (elétron em n = 2, mesmo ângulo). O resto esmaece (45%);
    duas marcas douradas em n = 2 (topo e base) recebem os rótulos da edição; um arco dourado com ponta
    de seta percorre a órbita junto com o elétron e cada marca pulsa quando ele passa: o raciocínio anda em círculos."""
    DUR = 12.5
    E = OrbitasEstacionarias
    CX, CY, R = E.CX, E.CY, E.RN[2]
    W = 2 * math.pi / E.T2
    ARC = 1.8                                     # comprimento angular do arco dourado (rad)
    MARCAS = (math.pi / 2, -math.pi / 2)          # topo e base

    def __init__(self):
        n, t0, _ = self.E.SLOTS[-1]
        self.th0 = math.pi / 2 + 2.3 * (len(self.E.SLOTS) - 1) + self.W * (self.E.DUR - t0)

    def xy(self, u, r=None):
        r = self.R if r is None else r
        return self.CX + r * math.cos(u), self.CY - r * math.sin(u)

    def draw(self, cr, t):
        dim = 1 - 0.55 * smooth(t / 1.0)
        for r in self.E().cont: orbita(cr, self.CX, self.CY, r, 0.13 * dim, 1.4, None)
        for n, r in self.E.RN.items(): orbita(cr, self.CX, self.CY, r, 0.9 * (1 if n == 2 else dim), 2.8)
        ion(cr, self.CX, self.CY)
        th = self.th0 + self.W * t
        km = smooth((t - 1.0) / 0.8)              # marcas
        ka = smooth((t - 2.0) / 0.8)              # arco
        head = th - 0.13                          # ponta do arco logo atrás do elétron
        for m in self.MARCAS:
            age = ((head - m) % (2 * math.pi)) / self.W if t > 2.8 else 99
            pul = 1 - smooth(age / 0.5) if age < 0.5 else 0.0
            x0, y0 = self.xy(m, self.R - 18 - 5 * pul); x1, y1 = self.xy(m, self.R + 18 + 5 * pul)
            cr.move_to(x0, y0); cr.line_to(x1, y1)
            cr.set_source_rgba(*GOLD, km); cr.set_line_width(5 + 3 * pul); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            if age < 0.5: flash(cr, *self.xy(m), age, GOLD, 30, 0.5)
        if ka > 0.01:
            L = self.ARC * ka
            us = np.linspace(head - L, head, 60)
            pts = [self.xy(u) for u in us]
            cr.set_line_cap(cairo.LINE_CAP_BUTT)
            for i in range(len(pts) - 2):                     # cauda em degradê
                cr.move_to(*pts[i]); cr.line_to(*pts[i + 1])
                cr.set_source_rgba(*GOLD, ka * (i + 1) / len(pts)); cr.set_line_width(6); cr.stroke()
            seta_curva(cr, pts[-6:], GOLD, ka, 6, 20)
        if ka < 0.99:                             # rastro navy herdado da cena 5, cede lugar ao arco
            span = min(0.24 * self.W, 1.5)
            rastro_curvo(cr, [self.xy(u) for u in np.linspace(th - span, th, 14)], 1 - ka)
        electron(cr, *self.xy(th))


# ------------------------------------------------------------------ 6. momento angular: contínuo x L = n hbar
class MomentoAngular:
    """Esquerda: átomo em perspectiva com o vetor L (perpendicular ao plano da órbita).
    Direita: gráfico r x L. Órbita circular coulombiana: L = sqrt(m k e^2 r) -> r ∝ L^2; com L = n hbar, r = n^2 a0."""
    DUR = 18.0
    CX, CY, K = 500.0, 650.0, 0.30               # átomo; K = achatamento da perspectiva
    R1, U = 42.0, 110.0                          # r_1 (px) e px por hbar no vetor L
    T_REF, R_REF = 1.6, 168.0                    # período em r = 168 (Kepler: T ∝ r^1.5)
    GX0, GY0, GX, GY = 1130.0, 880.0, 190.0, 62.0  # gráfico: origem, px por hbar, px por a0
    KEYS = [(1.0, 2.4), (2.9, 1.25), (5.0, 3.05), (7.0, 2.0)]   # L/hbar na fase clássica
    T_MORPH = 7.0
    # estados de Bohr exibidos em sequência (crossfade, não salto): (n, início)
    SEQ = [(2, 8.6), (1, 11.0), (3, 13.2), (2, 15.4)]
    XF = 0.6

    def __init__(self):
        dt = 1 / 600
        ts = np.arange(0, self.DUR + 0.5, dt)
        Ls = np.array([self.Lc(x) for x in ts])
        rs = self.R1 * Ls ** 2
        w = 2 * math.pi / (self.T_REF * (rs / self.R_REF) ** 1.5)
        self.ts, self.rs = ts, rs
        self.th = -math.pi / 2 + np.concatenate([[0], np.cumsum(w[:-1] * dt)])
        self.Lvis = []                           # faixa de L já visitada (para traçar a curva)
        lo = hi = Ls[0]
        for L in Ls:
            lo, hi = min(lo, L), max(hi, L); self.Lvis.append((lo, hi))

    def Lc(self, t):
        K = self.KEYS
        if t <= K[0][0]: return K[0][1]
        for (t0, a), (t1, b) in zip(K, K[1:]):
            if t <= t1: return a + (b - a) * smooth((t - t0) / (t1 - t0))
        return K[-1][1]

    def idx(self, t): return min(max(int(t * 600), 0), len(self.ts) - 1)

    def proj(self, r, th): return self.CX + r * math.cos(th), self.CY - self.K * r * math.sin(th)

    def gp(self, L, r_a0): return self.GX0 + self.GX * L, self.GY0 - self.GY * r_a0

    def pesos(self, t):
        """Peso (0..1) de cada n na fase de Bohr."""
        w = {1: 0.0, 2: 0.0, 3: 0.0}
        if t < self.SEQ[0][1]: w[2] = 1.0; return w
        for i, (n, ts) in enumerate(self.SEQ):
            a = smooth((t - ts) / self.XF) if i > 0 else 1.0
            b = 1 - smooth((t - self.SEQ[i + 1][1]) / self.XF) if i + 1 < len(self.SEQ) else 1.0
            w[n] = max(w[n], min(a, b))
        return w

    def vetor_L(self, cr, L, a, ticks):
        if a <= 0.01: return
        x, y0 = self.CX, self.CY - R_ION - 2
        arrow(cr, x, y0, x, y0 - L * self.U, NAVY, a, 5, 20)
        for k in range(1, int(round(L))):
            tick(cr, x, y0 - k * self.U, False, a * ticks, 11)

    def eletron(self, cr, r, th, a, T_, t, frente):
        x, y = self.proj(r, th)
        if (math.sin(th) < 0) != frente: return
        w = 2 * math.pi / (self.T_REF * (r / self.R_REF) ** 1.5)
        span = min(0.24 * w, 1.5)
        rastro_curvo(cr, [self.proj(r, u) for u in np.linspace(th - span, th, 14)], a)
        electron(cr, x, y, a, 1.0 + 0.08 * (-math.sin(th)))

    def draw(self, cr, t):
        m = smooth((t - self.T_MORPH) / 1.6)
        w = self.pesos(t)

        def atomo():
            # órbitas
            if m < 1:
                i = self.idx(t)
                orbita(cr, self.CX, self.CY, self.rs[i], 0.42 * (1 - m), k=self.K)
            for n in (1, 2, 3):
                orbita(cr, self.CX, self.CY, self.R1 * n * n, m * (0.16 + 0.34 * w[n]), k=self.K)
            # estados a desenhar: (r, theta, L, alpha, ticks)
            est = []
            if m < 1 or t < self.SEQ[0][1]:
                i = self.idx(min(t, self.T_MORPH))
                ti = self.idx(t)
                est.append((self.rs[ti] if t < self.T_MORPH else self.R1 * 4, self.th[ti],
                            self.Lc(t), 1.0, m))
            else:
                for n in (1, 2, 3):
                    if w[n] > 0.01:
                        r = self.R1 * n * n
                        Tn = self.T_REF * (r / self.R_REF) ** 1.5
                        th = self.th[self.idx(self.T_MORPH)] + 2 * math.pi * (t - self.T_MORPH) / Tn
                        est.append((r, th, float(n), w[n], 1.0))
            for r, th, L, a, tk in est: self.eletron(cr, r, th, a, 0, t, False)
            ion(cr, self.CX, self.CY)
            for r, th, L, a, tk in est: self.vetor_L(cr, L, a, tk)
            for r, th, L, a, tk in est: self.eletron(cr, r, th, a, 0, t, True)

        def grafico():
            eixos(cr, self.GX0, self.GY0, 3.4 * self.GX + 20, 10.2 * self.GY + 10)
            for n in (1, 2, 3):
                tick(cr, *self.gp(n, 0), True, m)
                tick(cr, *self.gp(0, n * n), False, m)
            # curva clássica r = L^2 (faixa visitada); vira tracejado na quantização
            lo, hi = self.Lvis[self.idx(min(t, self.T_MORPH))]
            if t > 1.0 and m < 1:
                Ls = np.linspace(lo, hi, 120)
                curva(cr, [self.gp(L, L * L) for L in Ls], 1 - m)
            if m > 0:
                Ls = np.linspace(0, 3.2, 160)
                curva(cr, [self.gp(L, L * L) for L in Ls], 0.45 * m, 3.0, (12, 10))
            # ponto atual + guias
            if t < self.T_MORPH + 0.8:
                L = self.Lc(min(t, self.T_MORPH)); x, y = self.gp(L, L * L)
                a = 1 - smooth((t - self.T_MORPH) / 0.8)
                curva(cr, [(x, y), (x, self.GY0)], 0.5 * a, 2, (3, 8))
                curva(cr, [(x, y), (self.GX0, y)], 0.5 * a, 2, (3, 8))
                ponto(cr, x, y, a, 1.2)
            for n in (1, 2, 3):
                x, y = self.gp(n, n * n)
                b = t - (self.T_MORPH + 0.6 + 0.3 * n)
                pop = smooth(b / 0.25)
                if pop <= 0: continue
                flash(cr, x, y, b, NAVY, 26, 0.5)
                ponto(cr, x, y, pop, 1.0 + 0.35 * w[n])
                if t > self.SEQ[0][1] and w[n] > 0.01:
                    curva(cr, [(x, y), (x, self.GY0)], 0.5 * w[n], 2, (3, 8))
                    curva(cr, [(x, y), (self.GX0, y)], 0.5 * w[n], 2, (3, 8))

        def f():
            atomo(); grafico()
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 3º postulado: utilidades
C_FOT = 380.0                                     # velocidade dos fótons no close-up (px/s)
LAM_HA, LAM_HB = 656.3, 486.1                     # H-alfa (3->2) e H-beta (4->2), nm
def lam_px(nm): return 46.0 * nm / 700.0          # lambda_px ∝ lambda (vermelho 700 nm = 46 px)


def eletron_em(cr, cx, cy, r, th, w, a=1.0, s=1.0, idade=99.0):
    """Elétron em órbita circular (tela: anti-horário) com rastro; idade = tempo desde que (re)apareceu."""
    if a <= 0.01: return
    xy = lambda u: (cx + r * math.cos(u), cy - r * math.sin(u))
    span = min(0.24 * w, 1.5, w * max(idade, 0))
    if span > 0.02: rastro_curvo(cr, [xy(u) for u in np.linspace(th - span, th, 14)], a, s)
    electron(cr, *xy(th), a, s)


def foton_radial(cr, c, d, t, t0, col, lam, dist_fade, ymax=None):
    """Fóton saindo de c na direção d a partir de t0; entra com fade (30% iniciais de 200 px) e some perto de dist_fade."""
    if t < t0: return
    u = C_FOT * (t - t0)
    a = smooth(u / 60) * (1 - smooth((u - dist_fade + 120) / 120))
    packet(cr, np.asarray(c) + u * np.asarray(d), d, lam, a, col)


class SaltoOrbitas:
    """Elétron que some de uma órbita e reaparece em outra no mesmo ângulo (mesmo recurso da cena 5)."""
    FO, GAP = 0.4, 0.2

    def __init__(self, cx, cy, segs):
        # segs: lista de (r, w, th_inicio, t_inicio, t_fim) — t_fim = início do fade-out
        self.cx, self.cy, self.segs = cx, cy, segs

    def draw(self, cr, t):
        for i, (r, w, th0, t0, t1) in enumerate(self.segs):
            if t < t0 or t > t1 + self.FO: continue
            fin = 1.0 if i == 0 else smooth((t - t0) / self.FO)
            fout = 1 - smooth((t - t1) / self.FO)
            eletron_em(cr, self.cx, self.cy, r, th0 + w * (t - t0), w, fin * fout, 0.6 + 0.4 * fin, t - t0)

    def pos(self, i, t):
        r, w, th0, t0, _ = self.segs[i]; th = th0 + w * (t - t0)
        return np.array([self.cx + r * math.cos(th), self.cy - r * math.sin(th)]), th


# ------------------------------------------------------------------ 7. transições: absorção e emissão
class Transicoes:
    """Mesma cena da 5 (n = 1, 2, 3). Começa no ângulo final da 5, em n = 2.
    Fóton de 656 nm (3<->2 do hidrogênio) chega pela esquerda e é absorvido: 2 -> 3. Em n = 3 não irradia.
    Depois emite um fóton igual e volta a n = 2."""
    E = OrbitasEstacionarias
    CX, CY = E.CX, E.CY

    def __init__(self):
        RN, T2 = self.E.RN, self.E.T2
        w = {n: 2 * math.pi / (T2 * (r / 168.0) ** 1.5) for n, r in RN.items()}
        n_, t0_, _ = self.E.SLOTS[-1]
        th_ini = math.pi / 2 + 2.3 * (len(self.E.SLOTS) - 1) + w[2] * (self.E.DUR - t0_)
        th2 = lambda t: th_ini + w[2] * t
        # absorção quando o elétron estiver do lado esquerdo (cos θ mínimo) entre 3,2 e 5,6 s
        ts = np.arange(3.2, 5.6, 0.002)
        self.t_abs = float(ts[np.argmin([math.cos(th2(x)) for x in ts])])
        th_abs = th2(self.t_abs)
        t3 = self.t_abs + SaltoOrbitas.FO + SaltoOrbitas.GAP
        th3 = lambda t: th_abs + w[3] * (t - t3)
        # emissão quando o elétron em n = 3 estiver do lado direito (cos θ máximo) entre +3,5 e +6,5 s
        ts = np.arange(self.t_abs + 3.5, self.t_abs + 6.5, 0.002)
        self.t_em = float(ts[np.argmax([math.cos(th3(x)) for x in ts])])
        th_em = th3(self.t_em)
        t2b = self.t_em + SaltoOrbitas.FO + SaltoOrbitas.GAP
        self.salto = SaltoOrbitas(self.CX, self.CY, [
            (RN[2], w[2], th_ini, 0.0, self.t_abs),
            (RN[3], w[3], th_abs, t3, self.t_em),
            (RN[2], w[2], th_em, t2b, 999.0)])
        self.p_abs = np.array([self.CX + RN[2] * math.cos(th_abs), self.CY - RN[2] * math.sin(th_abs)])
        self.p_em = np.array([self.CX + RN[3] * math.cos(th_em), self.CY - RN[3] * math.sin(th_em)])
        self.d_em = (self.p_em - [self.CX, self.CY]) / RN[3]
        self.x_in = -100.0
        self.t_in = self.t_abs - (self.p_abs[0] - self.x_in) / C_FOT
        self.col, self.lam = wl_rgb(LAM_HA), lam_px(LAM_HA)
        self.DUR = t2b + 4.0

    def draw(self, cr, t):
        for r in self.E().cont: orbita(cr, self.CX, self.CY, r, 0.13, 1.4, None)
        for r in self.E.RN.values(): orbita(cr, self.CX, self.CY, r, 0.9, 2.8)
        ion(cr, self.CX, self.CY)
        self.salto.draw(cr, t)
        # fóton absorvido: entra pela esquerda (fade nos primeiros 30%) e some ao chegar no elétron
        if self.t_in <= t < self.t_abs + 0.05:
            x = self.x_in + C_FOT * (t - self.t_in)
            a = smooth((x - self.x_in) / (0.3 * (self.p_abs[0] - self.x_in))) * (1 - smooth((x - self.p_abs[0] + 60) / 60))
            packet(cr, (x, self.p_abs[1]), (1, 0), self.lam, a, self.col)
        flash(cr, *self.p_abs, t - self.t_abs, self.col, 46, 0.45)
        # emissão: flash no ponto em n = 3 e fóton igual saindo radialmente
        flash(cr, *self.p_em, t - self.t_em, self.col, 46, 0.45)
        foton_radial(cr, self.p_em, self.d_em, t, self.t_em, self.col, self.lam, 900)


# ------------------------------------------------------------------ 8. Delta E = h f: átomo + diagrama de níveis
class DeltaE:
    """Esquerda: átomo (n = 2..5, r = 16 n^2; n = 1 cairia dentro do núcleo desenhado e é omitida).
    Direita: E_n = -13,6/n^2 eV, n = 2..5, a 255 px/eV (mesma escala do diagrama do fotoelétrico; n = 1 ficaria em y ~ 3600). Transições 3->2 (656 nm) e 4->2 (486 nm):
    seta na cor do fóton com comprimento = Delta E; fóton com cor e lambda reais. Entre as duas, o elétron
    é reposto em n = 4 por fade (reinício, não transição)."""
    DUR = 15.0
    AX, AY, R1 = 480.0, 540.0, 16.0
    TN2 = 1.0                                     # período em n = 2 (T ∝ n^3)
    Y0, S = 120.0, 255.0                          # E = 0 em y = 120; px por eV (igual ao fotoelétrico)
    XL0, XL1 = 1100.0, 1720.0                     # extensão dos níveis
    COLX = {3: 1330.0, 4: 1490.0}                 # coluna de cada transição no diagrama
    T_A, T_B = 2.6, 9.6                           # instantes das transições 3->2 e 4->2
    RESET = (6.6, 7.6)                            # some de n = 2 / reaparece em n = 4

    def __init__(self):
        self.w = {n: 2 * math.pi / (self.TN2 * (n / 2) ** 3) for n in range(2, 6)}
        self.r = {n: self.R1 * n * n for n in range(2, 6)}
        # ângulos de chegada escolhidos para os fótons saírem para áreas livres
        self.thA, self.thB = math.radians(140), math.radians(215)
        self.trans = {3: (self.T_A, self.thA, LAM_HA), 4: (self.T_B, self.thB, LAM_HB)}

    def yE(self, n): return self.Y0 + self.S * 13.6 / n ** 2

    def eletron_atomo(self, cr, t):
        FO, GAP = SaltoOrbitas.FO, SaltoOrbitas.GAP
        A, B = self.T_A, self.T_B
        r0, r1 = self.RESET
        def seg(n, th_ref, t_ref, t0, t1, primeiro=False):
            if t < t0 or t > t1 + FO: return
            fin = 1.0 if primeiro else smooth((t - t0) / FO)
            fout = 1 - smooth((t - t1) / FO)
            th = th_ref + self.w[n] * (t - t_ref)
            eletron_em(cr, self.AX, self.AY, self.r[n], th, self.w[n], fin * fout, 0.6 + 0.4 * fin, t - t0)
        seg(3, self.thA, A, 0.0, A, True)
        seg(2, self.thA, A + FO + GAP, A + FO + GAP, r0)
        seg(4, self.thB, B, r1, B)
        seg(2, self.thB, B + FO + GAP, B + FO + GAP, 999)

    def nivel_e(self, cr, t):
        """Elétron no diagrama: mesmo esquema de some/reaparece."""
        FO, GAP = SaltoOrbitas.FO, SaltoOrbitas.GAP
        A, B = self.T_A, self.T_B
        r0, r1 = self.RESET
        for n, x, t0, t1, prim in ((3, self.COLX[3], 0, A, True), (2, self.COLX[3], A + FO + GAP, r0, False),
                                   (4, self.COLX[4], r1, B, False), (2, self.COLX[4], B + FO + GAP, 999, False)):
            if t < t0 or t > t1 + FO: continue
            fin = 1.0 if prim else smooth((t - t0) / FO)
            fout = 1 - smooth((t - t1) / FO)
            ponto(cr, x + 30, self.yE(n), fin * fout, 0.6 + 0.4 * fin)

    def draw(self, cr, t):
        def f():
            # ---- átomo
            for n in range(2, 6): orbita(cr, self.AX, self.AY, self.r[n], 0.9, 2.8)
            ion(cr, self.AX, self.AY)
            self.eletron_atomo(cr, t)
            for n, (tt, th, nm) in self.trans.items():
                col = wl_rgb(nm)
                p = np.array([self.AX + self.r[n] * math.cos(th), self.AY - self.r[n] * math.sin(th)])
                d = np.array([math.cos(th), -math.sin(th)])
                flash(cr, *p, t - tt, col, 46, 0.45)
                foton_radial(cr, p, d, t, tt, col, lam_px(nm), 470 - self.r[n] + 40)
            # ---- diagrama de níveis
            dashed_line(cr, [(self.XL0, self.Y0), (self.XL1, self.Y0)])
            for n in range(2, 6):
                y = self.yE(n)
                cr.move_to(self.XL0, y); cr.line_to(self.XL1, y)
                cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            for n, (tt, th, nm) in self.trans.items():
                k = smooth((t - tt) / 0.45)
                if k <= 0: continue
                x, ya, yb = self.COLX[n], self.yE(n) + 6, self.yE(2) - 6
                arrow(cr, x, ya, x, ya + (yb - ya) * k, wl_rgb(nm), 1.0, 4.6, 16)
            self.nivel_e(cr, t)
            divisor(cr)
        fade_group(cr, smooth(t / 0.8), f)


MODOS = {"colapso": Colapso, "sem_radiacao": SemRadiacao,
         "orbitas_permitidas": OrbitasPermitidas, "estabilidade": Estabilidade,
         "estacionarias": OrbitasEstacionarias, "argumento_circular": ArgumentoCircular,
         "momento_angular": MomentoAngular, "transicoes": Transicoes, "delta_E": DeltaE}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
