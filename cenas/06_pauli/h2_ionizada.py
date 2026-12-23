"""pauli_00_h2_ionizada — a molécula de hidrogênio ionizada (H2+), tema da tese de Pauli com Sommerfeld.

Dois átomos de H de Bohr (n = 1) se aproximam até R = 2a0 (distância de equilíbrio real do H2+, 1,06 Å);
um dos elétrons vai embora (ionização) e o que sobra passa a seguir uma órbita clássica de dois centros
(problema de Euler, integrada com os prótons fixos), entrelaçando os dois núcleos.

Uso (da raiz do repo):
    .venv/bin/python cenas/06_pauli/h2_ionizada.py renders/06_pauli/pauli_00_h2_ionizada.mp4
    .venv/bin/python cenas/06_pauli/h2_ionizada.py previews/h2 --frames 2.0,4.0,7.0,9.5

Física (unidades atômicas, prótons em x = ±1 a0):
- órbita n = 1 de Bohr: raio a0, velocidade 1, período 2π;
- órbita compartilhada ("oito", aprovada): oito quase periódico, lançado do ponto médio a 54° com
  v = 1,32 (E = −1,13 hartree), sem deriva e a ≥ 0,60 a0 dos núcleos; a parte visível
  começa no ponto mais à esquerda e o círculo de Bohr se funde nela em 0,6 s. RK4 adaptativo.
  (A 1ª versão, v = 0,9 a partir do círculo, descia volta a volta e passava a 0,10 a0 do núcleo.)
  "planetaria" (roseta em volta dos dois) fica como alternativa: --orbita planetaria.
- escala de tempo: 1 a.u. de tempo = 0,25 s (real: 2,4e-17 s), igual para as duas fases.
- 2D: corte plano do problema 3D.
"""
import sys
import math
import numpy as np
from estilo import *

A0 = 180.0                 # a0 em px
TAU = 0.25                 # s de vídeo por unidade atômica de tempo
OMEGA = 1.0 / TAU          # velocidade angular da órbita n = 1 (rad/s de vídeo)
CX, CY = 960.0, 540.0
X_LONGE, X_PERTO = 430.0, A0   # meia-distância entre prótons: inicial e final (R = 2a0)

T_APROX0, T_APROX1 = 1.0, 3.3  # aproximação
T_EJ = 3.6                     # elétron da direita parte
T_SW = 4.5                     # elétron da esquerda passa para a órbita de dois centros
T_PULSO = 8.4                  # pulso de brilho no traço compartilhado
T_FUSAO = 0.6                  # s: o círculo de Bohr se funde na órbita de dois centros
# condição inicial da órbita compartilhada (a.u.; y de tela para baixo): posição, velocidade
ORBITAS = {
    "oito": ((0.0, 0.0), (1.32 * math.cos(math.radians(54)), -1.32 * math.sin(math.radians(54)))),
    "planetaria": ((-2.0, 0.0), (0.0, -1.25)),
}
ORBITA = "oito"


def _acc(p):
    d1 = p - np.array([-1.0, 0.0]); d2 = p - np.array([1.0, 0.0])
    return -d1 / np.linalg.norm(d1) ** 3 - d2 / np.linalg.norm(d2) ** 3


def orbita_dois_centros(T, p0, v0):
    """RK4 com passo ∝ r^1.5 perto dos núcleos; devolve (t, x, y) em a.u."""
    p, v, t = np.array(p0, float), np.array(v0, float), 0.0
    ts, P = [0.0], [p.copy()]
    F = lambda s: np.concatenate([s[2:], _acc(s[:2])])
    while t < T:
        r = min(np.linalg.norm(p - [-1, 0]), np.linalg.norm(p - [1, 0]))
        dt = min(2e-3 * r ** 1.5, 2e-3)
        s = np.concatenate([p, v])
        k1 = F(s); k2 = F(s + dt / 2 * k1); k3 = F(s + dt / 2 * k2); k4 = F(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); p, v = s[:2], s[2:]; t += dt
        ts.append(t); P.append(p.copy())
    return np.array(ts), np.array(P)


class Cena:
    DUR = 10.5

    def __init__(self):
        T = (self.DUR - T_SW) / TAU + 0.5
        p0, v0 = ORBITAS[ORBITA]
        ts, P = orbita_dois_centros(T + 12.0, p0, v0)
        tu = np.arange(0, ts[-1], 0.004)                           # reamostra em passo uniforme
        ox = np.interp(tu, ts, P[:, 0]); oy = np.interp(tu, ts, P[:, 1])
        # a parte visível começa no primeiro ponto mais à esquerda (x mínimo local no lobo esquerdo),
        # onde a velocidade é vertical, como no círculo de Bohr; se lá o elétron desce, espelha em y
        i0 = next(i for i in range(1, len(ox) - 1) if ox[i] < -1 and ox[i] <= ox[i - 1] and ox[i] <= ox[i + 1])
        sy = -1.0 if oy[i0 + 1] > oy[i0] else 1.0
        n = int(T / 0.004)
        self.tu = tu[:n]; self.ox = ox[i0:i0 + n]; self.oy = sy * oy[i0:i0 + n]
        # fases: esquerdo no ponto do círculo mais próximo do início da órbita, no instante T_SW
        # (sentido horário na tela); direito em φ = −π/4 em T_EJ
        self.f_esq = math.atan2(self.oy[0], self.ox[0] + 1.0) - OMEGA * T_SW
        self.f_dir = -math.pi / 4 - OMEGA * T_EJ
        # saída do elétron da direita: tangente em φ = −π/4, direção (1, 1)/√2 (para baixo e à direita)
        self.ej_dir = np.array([1.0, 1.0]) / math.sqrt(2)

    # ---- geometria
    def meia_dist(self, t):
        return X_LONGE + (X_PERTO - X_LONGE) * smooth((t - T_APROX0) / (T_APROX1 - T_APROX0))

    def nucleos(self, t):
        d = self.meia_dist(t)
        return (CX - d, CY), (CX + d, CY)

    def e_esq(self, t):
        if t < T_SW:
            (x, y), _ = self.nucleos(t); f = self.f_esq + OMEGA * t
            return np.array([x + A0 * math.cos(f), y + A0 * math.sin(f)])
        u = (t - T_SW) / TAU
        p = np.array([CX + A0 * np.interp(u, self.tu, self.ox), CY + A0 * np.interp(u, self.tu, self.oy)])
        w = smooth((t - T_SW) / T_FUSAO)
        if w < 1:      # fusão suave: o círculo continua um instante e se mistura à órbita nova
            (x, y), _ = self.nucleos(t); f = self.f_esq + OMEGA * t
            p = (1 - w) * np.array([x + A0 * math.cos(f), y + A0 * math.sin(f)]) + w * p
        return p

    def e_dir(self, t):
        _, (x, y) = self.nucleos(t)
        if t < T_EJ:
            f = self.f_dir + OMEGA * t
            return np.array([x + A0 * math.cos(f), y + A0 * math.sin(f)])
        p0 = np.array([x + A0 * math.cos(-math.pi / 4), y + A0 * math.sin(-math.pi / 4)])
        s = t - T_EJ
        v0 = A0 * OMEGA                                      # continua com a velocidade orbital
        dist = v0 * s + 0.5 * 900.0 * s * s                  # e acelera suavemente para fora
        return p0 + self.ej_dir * dist

    def rastro(self, cr, fn, t, dur, a=1.0, s=1.0):
        ts = np.linspace(max(t - dur, 0.0), t, 14)
        rastro_curvo(cr, [fn(u) for u in ts], a, s)

    # ---- desenho
    def draw(self, cr, t):
        (xl, yl), (xr, yr) = self.nucleos(t)
        ent = smooth(t / 0.8)
        se = 1.3   # close-up do elétron

        # órbitas de Bohr (n = 1): desenham-se na entrada; a da direita se dissolve na ionização,
        # a da esquerda cede lugar ao traço compartilhado
        frac = smooth(t / 1.1)
        a_esq = 1 - smooth((t - T_SW) / 0.9)
        a_dir = 1 - smooth((t - T_EJ - 0.1) / 0.8)
        if a_dir > 0:
            pulso = math.exp(-((t - T_EJ - 0.15) / 0.3) ** 2)
            orbita_estacionaria(cr, xr, yr, A0, COR_NIVEL[1], a=0.9 * a_dir, lw=3.0, glow=1.0, frac=frac)
            if pulso > 0.02:
                halo_traco(cr, lambda: (cr.new_sub_path(), cr.arc(xr, yr, A0, 0, 2 * math.pi)), TEAL, pulso, 3.0)
        if a_esq > 0:
            orbita_estacionaria(cr, xl, yl, A0, COR_NIVEL[1], a=0.9 * a_esq, lw=3.0, glow=1.0, frac=frac)

        # traço compartilhado (caminho já percorrido), cresce a partir de T_SW
        if t > T_SW:
            u = (t - T_SW) / TAU
            n = int(np.searchsorted(self.tu, u))
            if n > 2:
                pts = [self.e_esq(T_SW + TAU * q) for q in self.tu[:n:2]] + [self.e_esq(t)]
                aparece = smooth((t - T_SW) / 0.6)
                pulso = math.exp(-((t - T_PULSO) / 0.55) ** 2)
                build = lambda: (cr.move_to(*pts[0]), [cr.line_to(*q) for q in pts[1:]])
                if pulso > 0.02:
                    halo_traco(cr, build, TEAL, 0.9 * pulso, 2.0)
                traco_brilho(cr, build, NAVY, a=(0.42 + 0.12 * pulso) * aparece, lw=2.0, glow=0.8)

        # núcleos (prótons)
        cr.save(); cr.translate(xl, yl); cr.scale(0.6 + 0.4 * ent, 0.6 + 0.4 * ent); cr.push_group()
        ion(cr, 0, 0); cr.pop_group_to_source(); cr.paint_with_alpha(ent); cr.restore()
        cr.save(); cr.translate(xr, yr); cr.scale(0.6 + 0.4 * ent, 0.6 + 0.4 * ent); cr.push_group()
        ion(cr, 0, 0); cr.pop_group_to_source(); cr.paint_with_alpha(ent); cr.restore()
        # pulso suave nos dois prótons junto com o pulso do traço (os dois "seguram" o mesmo elétron)
        pn = math.exp(-((t - T_PULSO) / 0.55) ** 2)
        if pn > 0.02:
            brilho(cr, xl, yl, 80, TEAL, 0.8 * pn); brilho(cr, xr, yr, 80, TEAL, 0.8 * pn)

        # elétron da direita: orbita, parte (flash discreto) e some antes da borda
        ae = smooth((t - 0.3) / 0.6)
        if t < T_EJ + 1.3:
            fora = 1 - smooth((t - T_EJ - 0.55) / 0.6)
            p = self.e_dir(t)
            brilho(cr, *self.e_dir(T_EJ), 46, TEAL, 0.9 * math.exp(-((t - T_EJ) / 0.25) ** 2))
            flash(cr, *self.e_dir(T_EJ), t - T_EJ, TEAL, rmax=44, dur=0.55)
            if fora > 0.01:
                self.rastro(cr, self.e_dir, t, 0.24, ae * fora, se)
                electron(cr, *p, ae * fora, se)

        # elétron da esquerda: Bohr e depois órbita de dois centros
        dur_r = 0.24 if t < T_SW else 0.16
        self.rastro(cr, self.e_esq, t, dur_r, ae, se)
        electron(cr, *self.e_esq(t), ae, se)


if __name__ == "__main__":
    if "--orbita" in sys.argv:                      # só para comparar prévias
        k = sys.argv.index("--orbita"); ORBITA = sys.argv[k + 1]; del sys.argv[k:k + 2]
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Cena(), out, stills)
