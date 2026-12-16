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


MODOS = {"colapso": Colapso, "sem_radiacao": SemRadiacao,
         "orbitas_permitidas": OrbitasPermitidas, "estabilidade": Estabilidade}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
