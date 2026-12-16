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


# ------------------------------------------------------------------ efeitos de transição (cenas de destaque 7 e 8)
def fx_antecipa(cr, xy, t, T, col, pre=0.6):
    """Emissão: o elétron acende antes do salto."""
    if T - pre <= t < T:
        k = smooth((t - (T - pre)) / pre)
        brilho(cr, *xy, 20 + 40 * k, col, 1.6 * k)


def fx_estouro(cr, p, t, T, col, rot=0.0):
    """Emissão: estouro no ponto de partida."""
    age = t - T
    if 0 <= age < 0.8:
        brilho(cr, *p, 40 + 90 * smooth(age / 0.8), col, 1.7 * (1 - smooth(age / 0.8)))
        estouro(cr, *p, age, col, 0.6, 80, 10, rot)
        flash(cr, *p, age, col, 60, 0.55)
        flash(cr, *p, age - 0.14, col, 48, 0.55)


def fx_implosao(cr, p, t, T, col, rot=0.0, dur=0.5):
    """Absorção: raios convergem e o brilho se contrai sobre o ponto até T; depois um lampejo curto."""
    age = t - (T - dur)
    if 0 <= age < dur:
        k = age / dur
        brilho(cr, *p, 120 - 85 * smooth(k), col, 1.7 * smooth(k))
        estouro(cr, *p, age, col, dur, 80, 10, rot, inverso=True)
    a2 = t - T
    if 0 <= a2 < 0.35:
        brilho(cr, *p, 34, col, 1.6 * (1 - smooth(a2 / 0.35)))
        flash(cr, *p, a2, col, 36, 0.35)


def fx_chegada(cr, p, t, Tc, col):
    """Elétron reaparece na órbita de destino: brilho que se abre e some."""
    ag = t - Tc
    if 0 <= ag < 0.7: brilho(cr, *p, 22 + 30 * smooth(ag / 0.7), col, 0.8 * (1 - smooth(ag / 0.7)))


def foton_sai(cr, p, d, t, T, col, lam, dist):
    """Fóton com halo saindo de p na direção d a partir de T."""
    if t < T: return
    u = C_FOT * (t - T)
    a = smooth(u / 60) * (1 - smooth((u - dist + 120) / 120))
    packet(cr, np.asarray(p) + u * np.asarray(d), d, lam, a, col, glow=1.0)


def foton_chega(cr, p, d, t, T, col, lam, dist):
    """Fóton com halo viajando na direção d e chegando em p no instante T (some nos últimos 40 px)."""
    u = C_FOT * (T - t)                       # distância que ainda falta
    if u < 0 or u > dist: return
    a = smooth((dist - u) / (0.3 * dist)) * smooth(u / 40)
    packet(cr, np.asarray(p) - u * np.asarray(d), d, lam, a, col, glow=1.0)


class Eletron:
    """Elétron que ocupa órbitas em sequência, sumindo e reaparecendo.
    segs: (n, th_ref, t_ref, t0, t1, fade_in, fade_out); t0 = começa a aparecer, t1 = começa a sumir."""
    def __init__(self, cx, cy, r, w, segs):
        self.cx, self.cy, self.r, self.w, self.segs = cx, cy, r, w, segs

    def th(self, i, t):
        n, thr, tr, *_ = self.segs[i]; return thr + self.w[n] * (t - tr)

    def xy(self, n, th): return self.cx + self.r[n] * math.cos(th), self.cy - self.r[n] * math.sin(th)

    def estados(self, t):
        out = []
        for i, (n, thr, tr, t0, t1, fi, fo) in enumerate(self.segs):
            if t < t0: continue
            fin = 1.0 if fi <= 0 else smooth((t - t0) / fi)
            a = fin * (1 - smooth((t - t1) / fo))
            if a > 0.01: out.append((n, self.th(i, t), a, 0.6 + 0.4 * fin, t - t0))
        return out

    def draw(self, cr, t):
        for n, th, a, s, age in self.estados(t):
            eletron_em(cr, self.cx, self.cy, self.r[n], th, self.w[n], a, s, age)


def halo_orbita(cr, cx, cy, r, col, h):
    halo_traco(cr, lambda: (cr.new_sub_path(), cr.arc(cx, cy, r, 0, 2 * math.pi)), col, h, 4.0)


def pulso(t, tc, sub=0.15, desc=1.0):
    """0 -> 1 -> 0 em torno de tc (subida rápida, descida lenta)."""
    if t < tc - sub or t > tc + desc: return 0.0
    return smooth((t - tc + sub) / sub) if t < tc else 1 - smooth((t - tc) / desc)


# ------------------------------------------------------------------ 7. transições: absorção e emissão (versão com brilho)
class Transicoes:
    """Começa com o visual da 5 (contínuo + estacionárias pontilhadas, elétron em n = 2 no ângulo final da 5)
    e em 1,2 s vira a versão de destaque: contínuo some, órbitas n = 1, 2, 3 sólidas nas cores COR_NIVEL.
    Absorção 2 -> 3 de um fóton de 656 nm (implosão) e, após uma pausa em n = 3 sem irradiar,
    emissão 3 -> 2 de um fóton igual (estouro)."""
    E = OrbitasEstacionarias
    CX, CY = E.CX, E.CY
    MORPH = (0.3, 1.5)
    J = 0.3                                       # some -> reaparece

    def __init__(self):
        RN, T2 = self.E.RN, self.E.T2
        self.RN = RN
        self.w = {n: 2 * math.pi / (T2 * (r / 168.0) ** 1.5) for n, r in RN.items()}
        n_, t0_, _ = self.E.SLOTS[-1]
        th_ini = math.pi / 2 + 2.3 * (len(self.E.SLOTS) - 1) + self.w[2] * (self.E.DUR - t0_)
        th2 = lambda t: th_ini + self.w[2] * t
        ts = np.arange(3.6, 6.0, 0.002)                    # absorção com o elétron do lado esquerdo
        self.t_abs = float(ts[np.argmin([math.cos(th2(x)) for x in ts])])
        self.th_abs = th2(self.t_abs)
        t3 = self.t_abs + self.J
        th3 = lambda t: self.th_abs + self.w[3] * (t - t3)
        ts = np.arange(self.t_abs + 3.5, self.t_abs + 6.5, 0.002)   # emissão com o elétron do lado direito
        self.t_em = float(ts[np.argmax([math.cos(th3(x)) for x in ts])])
        self.th_em = th3(self.t_em)
        self.el = Eletron(self.CX, self.CY, RN, self.w, [
            (2, th_ini, 0.0, 0.0, self.t_abs - 0.06, 0, 0.12),
            (3, self.th_abs, t3, t3, self.t_em - 0.06, 0.25, 0.12),
            (2, self.th_em, self.t_em + self.J, self.t_em + self.J, 999, 0.25, 0.1)])
        self.p_abs = np.array(self.el.xy(2, self.th_abs)); self.p_abs3 = np.array(self.el.xy(3, self.th_abs))
        self.p_em = np.array(self.el.xy(3, self.th_em)); self.p_em2 = np.array(self.el.xy(2, self.th_em))
        self.d_em = (self.p_em - [self.CX, self.CY]) / RN[3]
        self.col, self.lam = wl_rgb(LAM_HA), lam_px(LAM_HA)
        self.DUR = self.t_em + self.J + 4.0

    def draw(self, cr, t):
        m = smooth((t - self.MORPH[0]) / (self.MORPH[1] - self.MORPH[0]))
        for r in self.E().cont: orbita(cr, self.CX, self.CY, r, 0.13 * (1 - m), 1.4, None)
        pc, J = self.col, self.J
        for n, r in self.RN.items():
            orbita(cr, self.CX, self.CY, r, 0.9 * (1 - m), 2.8)
            orbita_estacionaria(cr, self.CX, self.CY, r, COR_NIVEL[n], 0.95 * m, 4.0)
        # halos de transição nas órbitas
        halo_orbita(cr, self.CX, self.CY, self.RN[2], pc, pulso(t, self.t_abs, 0.5, 0.5))      # partida (absorção)
        halo_orbita(cr, self.CX, self.CY, self.RN[3], pc, pulso(t, self.t_abs + J, 0.1, 1.2))  # chegada
        halo_orbita(cr, self.CX, self.CY, self.RN[3], pc, pulso(t, self.t_em, 0.6, 0.6))       # partida (emissão)
        halo_orbita(cr, self.CX, self.CY, self.RN[2], pc, pulso(t, self.t_em + J, 0.1, 1.2))   # chegada
        ion(cr, self.CX, self.CY)
        # absorção: fóton chega pela esquerda e implode no elétron
        foton_chega(cr, self.p_abs, (1, 0), t, self.t_abs, pc, self.lam, self.p_abs[0] + 100)
        fx_implosao(cr, self.p_abs, t, self.t_abs, pc, self.th_abs)
        fx_chegada(cr, self.p_abs3, t, self.t_abs + J, pc)
        # emissão
        for n, th, a, s, age in self.el.estados(t):
            if n == 3: fx_antecipa(cr, self.el.xy(3, th), t, self.t_em, pc)
        fx_estouro(cr, self.p_em, t, self.t_em, pc, self.th_em)
        foton_sai(cr, self.p_em, self.d_em, t, self.t_em, pc, self.lam, 900)
        fx_chegada(cr, self.p_em2, t, self.t_em + J, pc)
        self.el.draw(cr, t)


# ------------------------------------------------------------------ 8. Delta E = h f: átomo + diagrama (emissão 3->2, absorção 2->4)
class DeltaE:
    """Esquerda: átomo (n = 2..5, r = 16 n^2; n = 1 cairia dentro do núcleo desenhado e é omitida).
    Direita: E_n = -13,6/n^2 eV, n = 2..5, a 255 px/eV (escala do fotoelétrico; n = 1 ficaria em y ~ 3600).
    Órbita e nível de mesmo n com a mesma cor (COR_NIVEL).
    Emissão 3 -> 2 (656 nm): antecipação, estouro, fóton sai; seta vermelha DESCE e solta um fóton ondulado.
    Absorção 2 -> 4 (486 nm): fóton chega, implosão, elétron reaparece em n = 4; no diagrama o fóton ondulado
    chega à seta azul-ciano, que SOBE."""
    DUR = 15.0
    AX, AY, R1 = 480.0, 540.0, 16.0
    TN2 = 1.0
    Y0, S = 120.0, 255.0
    XL0, XL1 = 1080.0, 1660.0
    XA, XB, XE = 1270.0, 1430.0, 1350.0          # seta da emissão, seta da absorção, elétron no diagrama
    T_A = 3.6
    PRE, J, ARROW = 0.6, 0.3, 0.5
    T_E0 = 1.8

    def __init__(self):
        self.w = {n: 2 * math.pi / (self.TN2 * (n / 2) ** 3) for n in range(2, 6)}
        self.r = {n: self.R1 * n * n for n in range(2, 6)}
        self.thA = math.radians(140)
        # absorção perto de 8,6 s com o elétron (em n = 2) apontando para baixo-esquerda (~215°)
        base = self.T_A + self.J + ((math.radians(215) - self.thA) % (2 * math.pi)) / self.w[2]
        T2 = 2 * math.pi / self.w[2]
        self.T_B = base + round((8.6 - base) / T2) * T2
        self.thB = self.thA + self.w[2] * (self.T_B - self.T_A - self.J)
        A, B, J = self.T_A, self.T_B, self.J
        self.el = Eletron(self.AX, self.AY, self.r, self.w, [
            (3, self.thA, A, self.T_E0, A - 0.06, 0.4, 0.12),
            (2, self.thA, A + J, A + J, B - 0.06, 0.25, 0.12),
            (4, self.thB, B + J, B + J, 999, 0.25, 0.1)])
        self.cA, self.cB = wl_rgb(LAM_HA), wl_rgb(LAM_HB)

    def yE(self, n): return self.Y0 + self.S * 13.6 / n ** 2

    def entrada(self, n, t): return smooth((t - (0.2 + 0.25 * (n - 2))) / 1.0)

    def draw(self, cr, t):
        A, B, J, AR = self.T_A, self.T_B, self.J, self.ARROW
        cA, cB = self.cA, self.cB
        # halos (n, cor, intensidade) — mesmos tempos no átomo e no diagrama
        hal = [(3, cA, pulso(t, A, self.PRE, 0.6)), (2, cA, pulso(t, A + J, 0.1, 1.2)),
               (2, cB, pulso(t, B, 0.5, 0.5)), (4, cB, pulso(t, B + J, 0.1, 1.2))]
        # ---------------- átomo
        for n in range(2, 6):
            orbita_estacionaria(cr, self.AX, self.AY, self.r[n], COR_NIVEL[n], 0.95, 4.0, 1.0, self.entrada(n, t))
        for n, c, h in hal: halo_orbita(cr, self.AX, self.AY, self.r[n], c, h)
        ion(cr, self.AX, self.AY)
        # emissão 3 -> 2
        pA = np.array(self.el.xy(3, self.thA)); pA2 = np.array(self.el.xy(2, self.thA))
        dA = np.array([math.cos(self.thA), -math.sin(self.thA)])
        for n, th, a, s, age in self.el.estados(t):
            if n == 3: fx_antecipa(cr, self.el.xy(3, th), t, A, cA, self.PRE)
        fx_estouro(cr, pA, t, A, cA, self.thA)
        foton_sai(cr, pA, dA, t, A, cA, lam_px(LAM_HA), 470 - self.r[3] + 40)
        fx_chegada(cr, pA2, t, A + J, cA)
        # absorção 2 -> 4: fóton vem de fora, radialmente, até o elétron em n = 2
        pB = np.array(self.el.xy(2, self.thB)); pB4 = np.array(self.el.xy(4, self.thB))
        dB = -np.array([math.cos(self.thB), -math.sin(self.thB)])      # aponta para dentro
        foton_chega(cr, pB, dB, t, B, cB, lam_px(LAM_HB), 420)
        fx_implosao(cr, pB, t, B, cB, self.thB)
        fx_chegada(cr, pB4, t, B + J, cB)
        self.el.draw(cr, t)
        # ---------------- diagrama
        dashed_line(cr, [(self.XL0, self.Y0), (self.XL1, self.Y0)], a=0.45 * self.entrada(2, t))
        for n in range(2, 6):
            nivel(cr, self.XL0, self.XL1, self.yE(n), COR_NIVEL[n], 0.95, 5.0, 1.0, self.entrada(n, t))
        for n, c, h in hal:
            y = self.yE(n); halo_traco(cr, lambda y=y: (cr.move_to(self.XL0, y), cr.line_to(self.XL1, y)), c, h, 5.0)
        # seta da emissão: desce de n = 3 a n = 2, depois solta o fóton ondulado
        k = smooth((t - A) / AR)
        if k > 0:
            ya, yb = self.yE(3) + 8, self.yE(2) - 8; yt = ya + (yb - ya) * k
            seta_brilho(cr, self.XA, ya, self.XA, yt, cA, 1.0, 6.0, 24, 1.0)
            if k < 1: brilho(cr, self.XA, yt, 34, cA, 1.0)
            ag = t - (A + AR)
            if 0 <= ag < 0.6: brilho(cr, self.XA, yb, 26 + 30 * smooth(ag / 0.6), cA, 1 - smooth(ag / 0.6))
            if ag >= 0:
                u = C_FOT * ag; ym = (ya + yb) / 2
                a = smooth(u / 50) * (1 - smooth((u - 220) / 90))
                packet(cr, (self.XA - 30 - u, ym), (-1, 0), lam_px(LAM_HA), a, cA, L=110, A=13, lw=4.0, glow=1.0)
        # absorção: fóton ondulado chega pela direita até a seta; depois a seta sobe de n = 2 a n = 4
        ym = (self.yE(2) + self.yE(4)) / 2
        u = C_FOT * (B - t)
        if 0 <= u <= 300:
            a = smooth((300 - u) / 90) * smooth(u / 30)
            packet(cr, (self.XB + 30 + u, ym), (-1, 0), lam_px(LAM_HB), a, cB, L=110, A=13, lw=4.0, glow=1.0)
        k = smooth((t - B) / AR)
        if k > 0:
            ya, yb = self.yE(2) - 8, self.yE(4) + 8; yt = ya + (yb - ya) * k
            seta_brilho(cr, self.XB, ya, self.XB, yt, cB, 1.0, 6.0, 24, 1.0)
            if k < 1: brilho(cr, self.XB, yt, 34, cB, 1.0)
            ag = t - (B + AR)
            if 0 <= ag < 0.6: brilho(cr, self.XB, yb, 26 + 30 * smooth(ag / 0.6), cB, 1 - smooth(ag / 0.6))
        if 0 <= t - B < 0.35: brilho(cr, self.XB, self.yE(2), 30, cB, 1.4 * (1 - (t - B) / 0.35))
        # elétron no diagrama: chega ao nível de destino junto com a ponta da seta
        for n, th, a, s, age in self.el.estados(t):
            if n != 3 and age < AR - J: continue
            ponto(cr, self.XE, self.yE(n), a, s)
        divisor(cr)


MODOS = {"colapso": Colapso, "sem_radiacao": SemRadiacao,
         "orbitas_permitidas": OrbitasPermitidas, "estabilidade": Estabilidade,
         "estacionarias": OrbitasEstacionarias, "argumento_circular": ArgumentoCircular,
         "momento_angular": MomentoAngular, "transicoes": Transicoes, "delta_E": DeltaE}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
