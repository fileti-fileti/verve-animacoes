"""Modelo de Bohr–Sommerfeld (cenas 21 e 21b). Estilo com brilho; rótulos em Avenir cinza #6c6c6c (estilo.tipo).

Modos:
    orbitas  21. círculos de Bohr n = 1, 2, 3 -> elipses de Sommerfeld (mesmo a, b/a = k/n, núcleo no foco)
                 -> precessão (rosetas): o desenho fica cada vez mais emaranhado
    helio    21b. hidrogênio (1 elétron: roseta regular) x hélio (2 elétrons, problema de 3 corpos clássico: caos)

Escalas (NÃO reais, por clareza, a pedido do Eudão): a = A·n (real: a ∝ n²); período T ∝ a^1,5 (Kepler na escala
do desenho); precessão relativística de 60° por volta para k = 1, ∝ 1/k² (real: ~10⁻⁴ rad por volta).

Uso (da raiz do repo):
    .venv/bin/python cenas/05_sommerfeld/sommerfeld.py orbitas renders/05_sommerfeld/bs_21_orbitas.mp4
    .venv/bin/python cenas/05_sommerfeld/sommerfeld.py orbitas previews/bs21 --frames 3,12,22
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "04_bohr"))
import numpy as np
import cairo
from estilo import *
from bohr import fade_group, pulso
from bohr_quant import fase, TAM2

P_K1 = math.radians(60)                 # precessão por volta para k = 1 (exagerada), ∝ 1/k²


def rotulo(s, tam=TAM2, it=False):
    """Texto em Avenir cinza; o tipógrafo descarta " ", então as palavras são unidas por Esp."""
    pal = s.split(" "); itens = []
    for i, w in enumerate(pal):
        if i: itens.append(Esp(0.26))
        itens.append(T(w, it=it))
    return Equacao(Seq(*itens), tam)


def kepler_E(M, e):
    """Anomalia excêntrica: E − e sen E = M (Newton)."""
    M = np.asarray(M, float)
    E = M + e * np.sin(M) / (1 - e * np.cos(M) + 1e-9) if e > 0 else M.copy()
    for _ in range(12): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


class Orbita:
    """Elipse kepleriana com núcleo no foco: semieixo a, b = a·k/n, perigeu na direção phi (ângulo matemático)."""
    def __init__(self, n, k, A, phi0, M0, T1):
        self.n, self.k = n, k
        self.a = A * n; self.b = self.a * k / n; self.e = math.sqrt(1 - (k / n) ** 2)
        self.phi0, self.M0 = phi0, M0
        self.T = T1 * n ** 1.5                     # Kepler: T ∝ a^1,5 (a ∝ n no desenho)
        self.Om = (P_K1 / k ** 2) / self.T         # precessão (rad por unidade de tempo orbital)

    def phi(self, tau, tauP): return self.phi0 + self.Om * np.maximum(np.asarray(tau) - tauP, 0.0)

    def pos(self, N, tau, tauP=1e9):
        """posição na tela no tempo orbital tau (aceita vetor)."""
        tau = np.asarray(tau, float)
        E = kepler_E(2 * math.pi * tau / self.T + self.M0, self.e)
        x, y = self.a * (np.cos(E) - self.e), self.b * np.sin(E)
        f = self.phi(tau, tauP); c, s = np.cos(f), np.sin(f)
        return np.stack([N[0] + x * c - y * s, N[1] - (x * s + y * c)], -1)


def elipse(cr, N, a, b, phi, col, a_=1.0, lw=4.0, glow=1.0):
    """Contorno da elipse (foco em N, perigeu em phi) com brilho."""
    e = math.sqrt(max(1 - (b / a) ** 2, 0.0))
    def build():
        cr.save(); cr.translate(*N); cr.scale(1, -1); cr.rotate(phi); cr.translate(-a * e, 0); cr.scale(a, b)
        cr.new_sub_path(); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
    traco_brilho(cr, build, col, a_, lw, glow)


def eletron_orb(cr, orb, N, tau, tauP, a=1.0, w=1.0):
    """Elétron com rastro curvo (últimos 0,24 s de tempo de tela = 0,24·w de tempo orbital)."""
    if a <= 0.01: return
    pts = orb.pos(N, np.linspace(tau - 0.24 * w, tau, 16), tauP)
    rastro_curvo(cr, pts, a); electron(cr, *pts[-1], a)


def polilinha(cr, pts, col, a, lw=1.8):
    if len(pts) < 2 or a <= 0.005: return
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*col, a); cr.set_line_width(lw)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()


# ------------------------------------------------------------------ 21. círculos -> elipses -> rosetas
class Orbitas:
    DUR = 26.0
    A, T1 = 80.0, 1.6
    C0 = C1 = (960.0, 540.0)                      # núcleo no centro: a roseta n = 3, k = 1 (raio 1,94a = 466 px) cabe
    T_DESL = 5.0
    # (n, k, perigeu [graus], M0, início do morfismo): perigeus opostos aos apogeus da figura de referência
    ELIP = [(2, 1, 180, 0.3, 6.0), (3, 2, 90, 2.0, 8.6), (3, 1, 0, 4.2, 11.2)]
    D_MORF = 1.8
    T_PREC, WARP = 15.5, 2.0                      # início da precessão; aceleração extra do relógio orbital (até 3×)
    T_ROT_SAI = 15.0

    def __init__(self):
        cir = [Orbita(n, n, self.A, 0.0, m0, self.T1) for n, m0 in ((1, 0.8), (2, 2.6), (3, 4.9))]
        eli = [Orbita(n, k, self.A, math.radians(p), m0, self.T1) for n, k, p, m0, _ in self.ELIP]
        self.cir, self.eli = cir, eli
        self.rot = {n: Equacao(T(f"n = {n}"), 40) for n in (1, 2, 3)}

    def N(self, t): return lerp(self.C0, self.C1, smooth((t - self.T_DESL) / 1.5))

    def tau(self, t):
        """relógio orbital: 1× até T_PREC, depois acelera suavemente até (1 + WARP)×."""
        x = (t - self.T_PREC) / 2.0
        if x <= 0: return t
        G = 2 * (x ** 3 - x ** 4 / 2) if x < 1 else 1.0 + 2 * (x - 1)
        return t + self.WARP * G

    def draw(self, cr, t):
        N = self.N(t); tau = self.tau(t); tauP = self.T_PREC
        dt = 1 / 30
        w = (self.tau(t) - self.tau(t - dt)) / dt                  # velocidade do relógio (rastro proporcional)
        # rosetas: caminho percorrido desde o início da precessão
        aT = smooth((t - self.T_PREC) / 1.5)
        if aT > 0:
            for o in self.eli:
                ss = np.arange(tauP, tau, 0.006)
                if len(ss) > 1: polilinha(cr, o.pos(N, ss, tauP), COR_NIVEL[o.n], 0.30 * aT, 1.6)
        # círculos (k = n)
        for o in self.cir:
            k = smooth((t - 0.3 * o.n) / 1.2)
            orbita_estacionaria(cr, *N, o.a, COR_NIVEL[o.n], 0.95, 4.0, frac=k)
        # elipses: cópia do círculo que se achata (mesmo a, foco fixo no núcleo)
        for o, (n, k, p, m0, t0) in zip(self.eli, self.ELIP):
            m = smooth((t - t0) / self.D_MORF)
            if t < t0: continue
            b = o.a * (1 - m * (1 - k / n))
            h = pulso(t, t0 + self.D_MORF, 0.2, 1.0)
            if h > 0:
                e = math.sqrt(1 - (b / o.a) ** 2); ph = float(o.phi(tau, tauP))
                halo_traco(cr, lambda: (cr.save(), cr.translate(*N), cr.scale(1, -1), cr.rotate(ph),
                                        cr.translate(-o.a * e, 0), cr.scale(o.a, b), cr.new_sub_path(),
                                        cr.arc(0, 0, 1, 0, 2 * math.pi), cr.restore()), COR_NIVEL[n], 1.6 * h, 4.0)
            elipse(cr, N, o.a, b, float(o.phi(tau, tauP)), COR_NIVEL[n], 0.95 * smooth((t - t0) / 0.4), 4.0)
        ion(cr, *N)
        # elétrons
        for o in self.cir:
            eletron_orb(cr, o, N, tau, tauP, smooth((t - 1.2 - 0.2 * o.n) / 0.5), w)
        for o, (n, k, p, m0, t0) in zip(self.eli, self.ELIP):
            te = t0 + self.D_MORF
            if t < te - 0.1: continue
            xy = o.pos(N, tau, tauP)
            brilho(cr, *xy, 26, COR_NIVEL[n], 1.3 * pulso(t, te + 0.2, 0.25, 0.9))
            eletron_orb(cr, o, N, tau, tauP, smooth((t - te) / 0.5), w)
        # rótulos n = 1, 2, 3: coluna acima do núcleo, entre os círculos (as elipses passam a < 62 px do núcleo ali)
        sai = 1 - smooth((t - self.T_ROT_SAI) / 0.8)
        for o in self.cir:
            f = fase(t, 0.9 + 0.3 * o.n, 0.6)
            self.rot[o.n].draw(cr, N[0], N[1] - o.a - 40 + 12 + f["dy"], "c", f["a"] * sai)


# ------------------------------------------------------------------ 21b. hidrogênio x hélio
def simula_helio(Tend=48.0):
    """Hélio clássico plano: núcleo Z = 2 fixo, 2 elétrons com repulsão mútua (unidades atômicas).
    Velocity Verlet com passo adaptativo; suavização EPS no potencial (evita a singularidade no choque)."""
    Z, EPS = 2.0, 0.03
    def acc(r):
        a = np.zeros_like(r)
        for i in range(2):
            d = math.sqrt((r[i] ** 2).sum() + EPS ** 2); a[i] = -Z * r[i] / d ** 3
        rij = r[0] - r[1]; d = math.sqrt((rij ** 2).sum() + EPS ** 2)
        a[0] += rij / d ** 3; a[1] -= rij / d ** 3
        return a
    # condição inicial ligada por ≥ 45 u.a. (busca com semente fixa; ver JOURNAL 2026-12-17)
    r1, r2, ph, f1, f2 = 0.7837124170471141, 1.5430015424908778, 2.03870275476449, 0.7214035706398042, 0.949610352929575
    r = np.array([[r1, 0.0], [r2 * math.cos(ph), r2 * math.sin(ph)]])
    v1 = f1 * math.sqrt((Z - 0.3) / r1); v2 = f2 * math.sqrt((Z - 0.6) / r2)
    v = np.array([[0.0, v1], [-v2 * math.sin(ph), v2 * math.cos(ph)]])
    t, a = 0.0, acc(r); ts, rs = [0.0], [r.copy()]
    while t < Tend:
        rm = min(np.sqrt((r ** 2).sum(1)).min(), math.sqrt(((r[0] - r[1]) ** 2).sum()))
        dt = min(0.004, 0.01 * max(rm, EPS) ** 1.5)
        v += 0.5 * dt * a; r += dt * v; a = acc(r); v += 0.5 * dt * a; t += dt
        ts.append(t); rs.append(r.copy())
    return np.array(ts), np.array(rs)


class Helio:
    DUR = 18.0
    CH, CHe = (480.0, 560.0), (1440.0, 560.0)
    T0 = 1.2                                  # elétrons começam a andar
    U_HE = 2.75                               # u.a. de tempo por segundo de tela (período ~1,6 s em r ~ 1)
    PX_HE = 215.0                             # px por bohr no painel do hélio (|r| máx ≈ 1,86 -> 400 px)
    COR_HE = (hexc("#1f6f9c"), hexc("#2a9bc4"))

    def __init__(self):
        self.ts, self.rs = simula_helio(self.U_HE * (self.DUR - self.T0) + 1.0)
        # hidrogênio: n = 2, k = 1, núcleo no foco, a mesma precessão exagerada da 21 (60° por volta)
        self.h = Orbita(2, 1, 100.0, math.radians(200), 0.5, 1.1)
        self.lH, self.lHe = rotulo("hidrogênio"), rotulo("hélio")
        self.sH, self.sHe = rotulo("1 elétron", 40), rotulo("2 elétrons", 40)

    def he(self, s):
        """posições na tela dos 2 elétrons no tempo de tela s (≥ 0), por interpolação."""
        u = np.clip(np.asarray(s, float) * self.U_HE, 0, self.ts[-1])
        out = []
        for i in range(2):
            x = np.interp(u, self.ts, self.rs[:, i, 0]); y = np.interp(u, self.ts, self.rs[:, i, 1])
            out.append(np.stack([self.CHe[0] + self.PX_HE * x, self.CHe[1] - self.PX_HE * y], -1))
        return out

    def draw(self, cr, t):
        cr.set_source_rgba(*NAVY, 0.15 * smooth(t / 0.8)); cr.rectangle(959, 150, 2, 860); cr.fill()
        aT = smooth((t - self.T0 - 0.4) / 1.2)
        s = max(t - self.T0, 0.0)
        # hidrogênio: elipse que precessiona + roseta
        tau = s; o = self.h
        ss = np.arange(0.0, tau, 0.005)
        if len(ss) > 1: polilinha(cr, o.pos(self.CH, ss, 0.0), COR_NIVEL[2], 0.32 * aT, 1.6)
        elipse(cr, self.CH, o.a, o.b, float(o.phi(tau, 0.0)), COR_NIVEL[2], 0.9 * smooth(t / 1.0), 4.0)
        ion(cr, *self.CH)
        eletron_orb(cr, o, self.CH, tau, 0.0, smooth((t - 0.6) / 0.5))
        # hélio: trajetórias clássicas acumuladas
        if s > 0:
            ss = np.arange(0.0, s, 1 / 240)
            if len(ss) > 1:
                for c, P in zip(self.COR_HE, self.he(ss)): polilinha(cr, P, c, 0.34 * aT, 1.6)
        ion(cr, *self.CHe, 25)
        for P in self.he(np.linspace(max(s - 0.24, 0), s, 16) if s > 0 else np.zeros(2)):
            a = smooth((t - 0.6) / 0.5)
            if s > 0.02: rastro_curvo(cr, P, a)
            electron(cr, *P[-1], a)
        # rótulos
        for i, (l, sub, c) in enumerate(((self.lH, self.sH, self.CH), (self.lHe, self.sHe, self.CHe))):
            f = fase(t, 0.3 + 0.3 * i, 0.6); g = fase(t, 0.6 + 0.3 * i, 0.6)
            l.draw(cr, c[0], 92 + f["dy"], "c", f["a"])
            sub.draw(cr, c[0], 148 + g["dy"], "c", g["a"])


MODOS = {"orbitas": Orbitas, "helio": Helio}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
