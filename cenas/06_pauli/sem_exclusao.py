"""Vídeo 09 (Pauli): sem o princípio de exclusão, todos os elétrons cairiam no estado de menor energia ->
átomos sem camadas nem valência (iguais a um gás nobre) -> sem moléculas -> sem vida. Sem texto. Quadro inteiro. 27 s.

Átomos de Bohr planos (anéis COR_NIVEL[n], como na p24); valência = brilho dourado nos elétrons da camada externa.
Fases:
    1 (0–7,8)    Oxigênio grande (2 + 6). Os 6 elétrons externos caem um a um para o n = 1 (a camada n = 2 some,
                 o brilho de valência apaga): todos no estado de menor energia.
    2 (7,8–13,4) O encolhe para uma fileira C, N, O, Na (normais, com valência) + He à direita. C, N, Na colapsam
                 juntos; entra o He de verdade; os cinco pulsam: todos com o mesmo desenho, sem valência.
    3 (13,6–19,8) Só o O colapsado, ampliado; fantasma tracejado da H₂O real (anel n = 2 do O, anéis dos H, pares
                 compartilhados em dourado). Dois H se aproximam, não se ligam e se afastam; ✗ vermelho.
    4 (19,8–27)  A cena encolhe para a esquerda; dupla hélice estilizada (fitas navy, pontes douradas) à direita.
                 As pontes se rompem da esquerda para a direita, as fitas se desfazem em átomos soltos. Parado de ~25,5 s.

Física / ressalvas: segue o áudio (contrafactual). Com elétrons sem exclusão (bósons), todos iriam ao 1s e os átomos
perderiam camadas e valência; a ligação química em si não some (o H₂ já usa um orbital com dois elétrons), o que some é a
saturação da valência e a variedade química; o efeito mais drástico seria o colapso da matéria (Dyson–Lenard, 1967).
O raio do n = 1 é mantido fixo (na realidade encolheria com a perda de blindagem). O H é igual com ou sem exclusão
(1 elétron); a falha da molécula vem do O. Hélice qualitativa (sem escala de passo/raio).
Uso:
    .venv/bin/python cenas/06_pauli/sem_exclusao.py renders/06_pauli/pauli_30_sem_exclusao.mp4
    .venv/bin/python cenas/06_pauli/sem_exclusao.py previews/pv30 --frames 5,12.4,18,23.4
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from zeeman_stark import errado

RB = {1: 75.0, 2: 145.0, 3: 215.0}
WROT = {1: 14.0, 2: 9.0, 3: 6.5}
CONF = {"He": (2,), "C": (2, 4), "N": (2, 5), "O": (2, 6), "Na": (2, 8, 1)}


def ang_lugar(n, j):
    if n == 1: return (90, 270)[j]
    if n == 3: return 90
    return 90 - 45 * (0, 4, 2, 6, 1, 5, 3, 7)[j]


def dang(a, b):
    """menor diferença angular b - a (graus)."""
    return (b - a + 180) % 360 - 180


def atomo(cr, t, cx, cy, s, el, f, val=1.0, a=1.0, g1=0.0, flashes=None):
    """Átomo plano. f: lista de progresso de queda (0..1) de cada elétron externo (na ordem dos lugares);
    val: brilho de valência; g1: halo de pulso no anel n = 1; flashes: {i: idade} na chegada ao n = 1."""
    if a <= 0.01: return
    es = 0.75 if s < 1 else 1.0
    ext = [(n, j) for n, c in enumerate(CONF[el][1:], 2) for j in range(c)]
    f = list(f) + [0.0] * (len(ext) - len(f))
    m = 2 + sum(f)                                       # ocupação efetiva do n = 1
    r1 = WROT[1] * t
    # anéis
    for n in range(1, len(CONF[el]) + 1):
        if n == 1: an = 1.0
        else:
            fs = [f[i] for i, (nn, j) in enumerate(ext) if nn == n]
            an = 1 - min(fs)
        if an <= 0.01: continue
        orbita_estacionaria(cr, cx, cy, RB[n] * s, COR_NIVEL[n], an * a, 3.5 * es, 0.6)
        if n == 1 and g1 > 0.01:
            halo_traco(cr, lambda: cr.arc(cx, cy, RB[1] * s, 0, 2 * math.pi), COR_NIVEL[1], g1 * a, 4.0)
    ion(cr, cx, cy, R_ION * (0.8 if s < 1 else 1.0)) if a >= 0.999 else \
        fade_group(cr, a, lambda: ion(cr, cx, cy, R_ION * (0.8 if s < 1 else 1.0)))
    # elétrons: n = 1 nos lugares 0, 1; externos caem para o lugar 2 + i
    pts = []
    for i in range(2):
        th = math.radians(r1 + 90 + 360 * i / m)
        pts.append((cx + RB[1] * s * math.cos(th), cy - RB[1] * s * math.sin(th), 0.0, i))
    for i, (n, j) in enumerate(ext):
        k = f[i]
        a_out = ang_lugar(n, j) + WROT[n] * t
        a_in = r1 + 90 + 360 * (2 + i) / m
        th = math.radians(a_out + dang(a_out, a_in) * k)
        R = (RB[n] + (RB[1] - RB[n]) * k) * s
        pts.append((cx + R * math.cos(th), cy - R * math.sin(th), 1 - k, 2 + i))
    for x, y, v, i in pts:
        if flashes and (i - 2) in flashes: flash(cr, x, y, flashes[i - 2], COR_NIVEL[1], 30)
        if v * val > 0.01: brilho(cr, x, y, 46 * es, GOLD, min(v * val, 1.2) * a)
        electron(cr, x, y, a, es)


def hidrogenio(cr, t, cx, cy, s, a=1.0, ph=0.0):
    es = 0.75 if s < 1 else 1.0
    orbita_estacionaria(cr, cx, cy, RB[1] * s, COR_NIVEL[1], a, 3.5 * es, 0.6)
    fade_group(cr, a, lambda: ion(cr, cx, cy, R_ION * (0.8 if s < 1 else 1.0)))
    th = math.radians(WROT[1] * t + ph)
    electron(cr, cx + RB[1] * s * math.cos(th), cy - RB[1] * s * math.sin(th), a, es)


class SemExclusao:
    DUR = 27.0
    # fase 1
    C1 = (960.0, 520.0); S1 = 1.4
    T_F = [3.0 + 0.72 * i for i in range(6)]; D_F = 0.6
    # fase 2
    T_ENC = 7.8; ROW = {"C": 330.0, "N": 640.0, "O": 960.0, "Na": 1290.0, "He": 1640.0}; YR = 520.0; SR = 0.8
    T_IN, T_COL, T_HE, T_PUL = 8.6, 9.8, 11.0, 12.0
    # fase 3
    T_OUT, T_GR = 13.6, 13.9; C3 = (960.0, 470.0)
    T_FAN, T_H0, T_H1, T_RET, T_X = 15.0, 15.8, 17.6, 18.3, 19.0
    # fase 4
    T_MOV, T_HEL, T_QUE = 19.8, 20.3, 22.2

    def __init__(self):
        rng = np.random.default_rng(7)
        a = math.radians(52.25); d = 170.0
        self.h_alvo = [(-d * math.sin(a), d * math.cos(a)), (d * math.sin(a), d * math.cos(a))]
        self.h_ini = [(-620.0, 360.0), (620.0, 360.0)]
        # hélice
        self.HX0, self.HX1, self.HY, self.HA, self.HL = 1020.0, 1790.0, 540.0, 115.0, 250.0
        self.rung_x = np.arange(self.HX0 + 12, self.HX1 - 5, 27.0)
        n = len(self.rung_x)
        ang = rng.uniform(0, 2 * math.pi, (n, 2)); spd = rng.uniform(45, 110, (n, 2))
        self.vd = np.stack([spd * np.cos(ang), spd * np.sin(ang)], axis=-1)       # (n, 2 fitas, xy)

    # ------------------------------------------------------------ hélice
    def fase_hel(self, t):
        return 0.9 * min(t, self.T_QUE)                  # gira até começar a se desfazer

    def t_quebra(self, x):
        return self.T_QUE + 1.7 * (x - self.HX0) / (self.HX1 - self.HX0)

    def helice(self, cr, t):
        ka = smooth((t - self.HEL0()) / 1.0)
        if ka <= 0.01: return
        OFF = 2.3
        def y_of(x, fita, tt):
            ph = 2 * math.pi * (x - self.HX0) / self.HL + self.fase_hel(tt) + fita * OFF
            return self.HY + self.HA * math.sin(ph), math.cos(ph)
        # fitas (some localmente na quebra)
        xs = np.linspace(self.HX0, self.HX1, 260)
        for fita in (0, 1):
            for i in range(len(xs) - 1):
                xm = 0.5 * (xs[i] + xs[i + 1])
                kq = smooth((t - self.t_quebra(xm)) / 0.5)
                al = ka * (1 - kq)
                if al <= 0.01: continue
                y0, z0 = y_of(xs[i], fita, t); y1, z1 = y_of(xs[i + 1], fita, t)
                dz = 0.5 + 0.5 * 0.5 * (z0 + z1)
                cr.set_source_rgba(*NAVY, al * (0.35 + 0.6 * dz)); cr.set_line_width(2.5 + 2.5 * dz)
                cr.set_line_cap(cairo.LINE_CAP_ROUND)
                cr.move_to(xs[i], y0); cr.line_to(xs[i + 1], y1); cr.stroke()
        # pontes (douradas) e átomos das fitas
        for i, x in enumerate(self.rung_x):
            tq = self.t_quebra(x)
            tt = min(t, tq)
            (ya, za), (yb, zb) = y_of(x, 0, tt), y_of(x, 1, tt)
            kq = smooth((t - tq) / 0.35)
            if kq < 0.99:
                dz = 0.5 + 0.25 * (za + zb)
                cr.set_source_rgba(*GOLD, ka * (1 - kq) * (0.35 + 0.55 * dz)); cr.set_line_width(3.0)
                cr.move_to(x, ya); cr.line_to(x, yb); cr.stroke()
            if t >= tq: flash(cr, x, 0.5 * (ya + yb), t - tq, GOLD, 22)
            for fita, (y, z) in enumerate(((ya, za), (yb, zb))):
                dt = max(t - tq, 0.0)
                dd = 0.9 * (1 - math.exp(-dt / 0.9))
                px, py = x + self.vd[i, fita, 0] * dd, y + self.vd[i, fita, 1] * dd
                dz = 0.5 + 0.5 * z
                r = 5.0 + 2.5 * dz
                particle(cr, px, py, r, COR_NIVEL[2], ka * (0.5 + 0.5 * dz) * (1 - 0.3 * smooth(dt / 1.0)), 1.6)

    def HEL0(self): return self.T_HEL

    # ------------------------------------------------------------ fases
    def draw(self, cr, t):
        if t < self.T_OUT + 0.6: self.fase12(cr, t)
        if t >= self.T_OUT:
            km = smooth((t - self.T_MOV) / 1.2)
            if km > 0.0:
                cr.save()
                cx, cy = self.C3
                cr.translate(cx + (520 - cx) * km, cy + (520 - cy) * km); cr.scale(1 - 0.22 * km, 1 - 0.22 * km)
                cr.translate(-cx, -cy)
                self.fase3(cr, t); cr.restore()
            else:
                self.fase3(cr, t)
        if t >= self.T_HEL: self.helice(cr, t)

    def queda_O(self, t):
        f = [smooth((t - tf) / self.D_F) for tf in self.T_F]
        fl = {i: t - tf - self.D_F for i, tf in enumerate(self.T_F) if 0 <= t - tf - self.D_F < 0.5}
        return f, fl

    def fase12(self, cr, t):
        a0 = smooth(t / 1.0)
        ko = 1 - smooth((t - self.T_OUT) / 0.6)              # saída dos outros (fase 3)
        # O: grande no centro -> encolhe na fileira; depois (fase 3) é desenhado por fase3
        f, fl = self.queda_O(t)
        val = smooth((t - 1.0) / 0.8) * (1 + 0.6 * pulso(t, 2.0, 0.3, 0.8))
        ke = smooth((t - self.T_ENC) / 1.0)
        s = self.S1 + (self.SR - self.S1) * ke
        g = pulso(t, self.T_PUL + 0.18 * 2, 0.15, 0.8)
        if t < self.T_OUT:
            atomo(cr, t, self.C1[0], self.C1[1], s, "O", f, val, a0, g1=g, flashes=fl)
        # C, N, Na: entram normais e colapsam juntos; He entra depois
        for i, el in enumerate(("C", "N", "Na")):
            ka = smooth((t - self.T_IN - 0.15 * i) / 0.8) * ko
            if ka <= 0.01: continue
            nx = sum(CONF[el][1:])
            ff = [smooth((t - self.T_COL - 0.07 * j) / 0.9) for j in range(nx)]
            flx = {j: t - self.T_COL - 0.07 * j - 0.9 for j in range(nx) if 0 <= t - self.T_COL - 0.07 * j - 0.9 < 0.5}
            gi = pulso(t, self.T_PUL + 0.18 * (0, 1, 3)[i], 0.15, 0.8)
            atomo(cr, t, self.ROW[el], self.YR, self.SR, el, ff, 1.0, ka, g1=gi, flashes=flx)
        kh = smooth((t - self.T_HE) / 0.6) * ko
        if kh > 0.01:
            atomo(cr, t, self.ROW["He"], self.YR, self.SR, "He", [], 0.0, kh, g1=pulso(t, self.T_PUL + 0.18 * 4, 0.15, 0.8))

    def fase3(self, cr, t):
        cx, cy = self.C3
        kg = smooth((t - self.T_GR) / 1.2)
        # O colapsado: da fileira (960, 520, 0.62) para (960, 470, 1.0)
        x = self.ROW["O"] + (cx - self.ROW["O"]) * kg; y = self.YR + (cy - self.YR) * kg
        s = self.SR + (1.0 - self.SR) * kg
        if t >= self.T_OUT:
            atomo(cr, t, x, y, s, "O", [1.0] * 6, 0.0, 1.0)
        # fantasma tracejado da H₂O real
        kf = smooth((t - self.T_FAN) / 1.0)
        if kf > 0.01:
            cr.save(); cr.set_dash([7, 8])
            cr.arc(cx, cy, RB[2], 0, 2 * math.pi); cr.set_source_rgba(*COR_NIVEL[2], 0.42 * kf); cr.set_line_width(2.2); cr.stroke()
            for hx, hy in self.h_alvo:
                cr.arc(cx + hx, cy + hy, RB[1], 0, 2 * math.pi); cr.set_source_rgba(*COR_NIVEL[1], 0.32 * kf); cr.stroke()
            cr.restore()
            for hx, hy in self.h_alvo:
                L = math.hypot(hx, hy); ux, uy = hx / L, hy / L
                px, py = cx + ux * 122, cy + uy * 122
                for sg in (-1, 1):
                    ex, ey = px - uy * 11 * sg, py + ux * 11 * sg
                    brilho(cr, ex, ey, 34, GOLD, 0.45 * kf)
                    cr.arc(ex, ey, R_E * 0.9, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, 0.55 * kf)
                    cr.set_line_width(2.0); cr.stroke()
        # os dois H: chegam, não se ligam, se afastam
        kh = smooth((t - self.T_H0 + 0.4) / 0.6)
        if kh > 0.01:
            p = smooth((t - self.T_H0) / (self.T_H1 - self.T_H0)) - 0.42 * smooth((t - self.T_RET) / 1.6)
            wob = 4.0 * math.sin(2 * math.pi * 3.2 * (t - self.T_H1)) * pulso(t, self.T_H1 + 0.3, 0.2, 0.5)
            for i, ((hx, hy), (sx, sy)) in enumerate(zip(self.h_alvo, self.h_ini)):
                L = math.hypot(hx, hy)
                xx = cx + sx + (hx - sx) * p + hx / L * wob; yy = cy + sy + (hy - sy) * p + hy / L * wob
                hidrogenio(cr, t, xx, yy, 1.0, kh, ph=(0, 180)[i])
        kx = smooth((t - self.T_X) / 0.5)
        if kx > 0.01:
            errado(cr, cx, cy + 228, kx, 1.4, 1.0 + 1.5 * pulso(t, self.T_X + 0.3, 0.2, 1.0))


if __name__ == "__main__":
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(SemExclusao(), out, stills)
