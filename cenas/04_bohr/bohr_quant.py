"""Modelo de Bohr quantitativo — raios e energias (cenas 9 a 16). Estilo com brilho, equações DENTRO do vídeo
(exceção à regra 2 aprovada para este bloco), tipografadas com estilo.tipo (Avenir Next Medium, cinza #6c6c6c
como as equações da edição; o π vem da Helvetica Neue). As cores ficam só nos elementos do átomo.

Modos (piloto):
    raios               9. intro: órbitas n = 1, 2, 3 e os raios r1, r2, r3 crescendo do núcleo, com rótulos
    raios_sem_rotulos   9 sem os rótulos r_n
    forca               10. força elétrica = força centrípeta, F = ma -> (1/4πε0) e²/r² = m v²/r

Uso (da raiz do repo):
    .venv/bin/python cenas/04_bohr/bohr_quant.py raios renders/04_bohr/bohr_9_raios.mp4
    .venv/bin/python cenas/04_bohr/bohr_quant.py forca previews/bq_forca --frames 3,9
"""
import sys, math
import numpy as np
from estilo import *
from bohr import fade_group, eletron_em, pulso

TAM, TAM2 = 80, 52                     # corpo da equação principal e das secundárias/rótulos
T_REF, R_REF = 3.0, 200.0              # período em r = 200 px; Kepler: T ∝ r^1.5 (T_n ∝ n^3)


def omega(r): return 2 * math.pi / (T_REF * (r / R_REF) ** 1.5)


def dir_tela(th): return math.cos(th), -math.sin(th)          # ângulo matemático (anti-horário) -> tela


def raio(cr, cx, cy, th, L, col, a=1.0, ponta=0.0):
    """Raio do núcleo até a distância L na direção th, com brilho; ponta > 0 acende a ponta (crescimento)."""
    if a <= 0.01 or L <= R_ION: return
    ux, uy = dir_tela(th)
    traco_brilho(cr, lambda: (cr.move_to(cx + ux * R_ION, cy + uy * R_ION), cr.line_to(cx + ux * L, cy + uy * L)),
                 col, a, 4.0)
    if ponta > 0: brilho(cr, cx + ux * L, cy + uy * L, 24, col, a * ponta)


def halo_circ(cr, cx, cy, r, col, h):
    halo_traco(cr, lambda: (cr.new_sub_path(), cr.arc(cx, cy, r, 0, 2 * math.pi)), col, h, 4.0)


# ------------------------------------------------------------------ 9. intro: raios das órbitas
class Raios:
    """Átomo de Bohr com n = 1, 2, 3 (r = 50, 200, 450 px: r ∝ n², escala de 50 px por a0) e o elétron em n = 2.
    Os raios crescem do núcleo em leque (r1, r2, r3), cada um na cor de n; ao tocar a órbita, ela pulsa."""
    DUR = 10.0
    CX, CY = 960.0, 540.0
    RN = {1: 50.0, 2: 200.0, 3: 450.0}
    TH = {1: math.radians(120), 2: math.radians(45), 3: math.radians(-20)}    # leque
    CRESCE = {1: (2.0, 0.8), 2: (3.4, 1.0), 3: (5.0, 1.3)}                   # (início, duração) de cada raio

    def __init__(self, rotulos=True):
        self.rotulos = rotulos
        self.lab = {n: Equacao(Idx("r", sub=str(n)), TAM2)
                    for n in self.RN}
        # rótulo: r1 entre as órbitas 1 e 2; r2 e r3 no meio do trecho do raio fora da órbita anterior
        self.pos_lab = {}
        for n, th in self.TH.items():
            d = 98.0 if n == 1 else (self.RN[n - 1] + self.RN[n]) / 2
            ux, uy = dir_tela(th); nx, ny = -math.sin(th), -math.cos(th)    # normal "anti-horária" na tela
            off = 38.0
            self.pos_lab[n] = (self.CX + ux * d + nx * off, self.CY + uy * d + ny * off)

    def draw(self, cr, t):
        cx, cy = self.CX, self.CY
        for n, r in self.RN.items():
            fr = smooth((t - (0.2 + 0.3 * (n - 1))) / 1.0)
            orbita_estacionaria(cr, cx, cy, r, COR_NIVEL[n], 0.95, 4.0, frac=fr)
            t0, d = self.CRESCE[n]
            halo_circ(cr, cx, cy, r, COR_NIVEL[n], 0.9 * pulso(t, t0 + d, 0.12, 1.0))
        for n, r in self.RN.items():
            t0, d = self.CRESCE[n]
            k = smooth((t - t0) / d)
            if k <= 0: continue
            L = R_ION + (r - R_ION) * k
            raio(cr, cx, cy, self.TH[n], L, COR_NIVEL[n], 1.0, 1.0 - smooth((t - t0 - d) / 0.5))
            ux, uy = dir_tela(self.TH[n])
            flash(cr, cx + ux * r, cy + uy * r, t - t0 - d, COR_NIVEL[n], 34, 0.5)
            if self.rotulos:
                al = smooth((t - t0 - d - 0.1) / 0.5)
                x, y = self.pos_lab[n]
                self.lab[n].draw(cr, x, y + 8 * (1 - al), "c", al)
        fade_group(cr, smooth(t / 0.6), lambda: ion(cr, cx, cy))
        th = math.radians(200) + omega(self.RN[2]) * t
        eletron_em(cr, cx, cy, self.RN[2], th, omega(self.RN[2]), smooth((t - 1.0) / 0.6), 1.0, t - 1.0)


# ------------------------------------------------------------------ 10. força elétrica = centrípeta
class Forca:
    """Esquerda: átomo com órbita circular genérica (pontilhada: ainda não é estacionária), elétron girando
    com F (dourado, para o núcleo), v (teal, tangente) e o raio r (navy, fixo). Direita: F = ma (linha 1);
    F vira a força de Coulomb e a vira v²/r (linha 2), termo a termo, com o vetor correspondente pulsando."""
    DUR = 15.0
    CX, CY, R = 500.0, 540.0, 280.0
    TH0, TH_R = math.radians(60), math.radians(215)
    LF, LV = 96.0, 150.0                            # comprimento dos vetores F e v (px, ilustrativos)
    XE, Y1, Y2 = 1420.0, 370.0, 640.0               # eixo das equações (centro x, linhas 1 e 2)

    def __init__(self):
        self.w = omega(self.R)
        self.eq1 = Equacao(Seq(T("F", id="F"), T(" = ", id="eq"), T("m", id="m"), T("a", id="a")), TAM)
        eps0 = Idx("ε", sub="0")
        coul = Seq(Frac("1", Seq("4π", eps0)), Frac(Idx("e", sup="2"), Idx(T("r", id="rA"), sup="2")),
                   id="Fc")
        acc = Frac(Idx(T("v", id="v"), sup="2"), T("r", id="rB"), id="acc")
        self.eq2 = Equacao(Seq(coul, T(" = ", id="eq2"), T("m", id="m2"), acc), TAM)
        self.p1, self.p2 = (self.XE, self.Y1, "c"), (self.XE, self.Y2, "c")
        self.G_FC, self.G_ACC = ("Fc", "rA"), ("acc", "v", "rB")

    # fases
    F_ON, V_ON, R_ON = 1.2, 2.2, 3.2
    EQ1 = 4.2
    VOO_F, VOO_M, VOO_A = (5.6, 1.4), (7.3, 1.0), (8.6, 1.4)
    DIM, BRILHA = 10.3, 11.4

    def eletron_xy(self, t):
        th = self.TH0 + self.w * t
        return th, self.CX + self.R * math.cos(th), self.CY - self.R * math.sin(th)

    def atomo(self, cr, t):
        cx, cy, R = self.CX, self.CY, self.R
        orbita(cr, cx, cy, R)
        # raio r (fixo), cresce do núcleo
        kr = smooth((t - self.R_ON) / 0.7)
        pr = pulso(t, self.VOO_A[0] + self.VOO_A[1], 0.15, 1.0) + pulso(t, self.VOO_F[0] + self.VOO_F[1], 0.15, 1.0)
        if kr > 0:
            raio(cr, cx, cy, self.TH_R, R_ION + (R - R_ION) * kr, NAVY, 1.0, 1.0 - smooth((t - self.R_ON - 0.7) / 0.4))
            if pr > 0:
                ux, uy = dir_tela(self.TH_R)
                halo_traco(cr, lambda: (cr.move_to(cx + ux * R_ION, cy + uy * R_ION), cr.line_to(cx + ux * R, cy + uy * R)),
                           NAVY, 0.8 * min(pr, 1.0), 4.0)
        ion(cr, cx, cy)
        th, x, y = self.eletron_xy(t)
        eletron_em(cr, cx, cy, R, th, self.w, 1.0, 1.0, t + 1.0)
        # vetores (por cima do elétron, saindo da borda dele)
        ux, uy = (cx - x) / R, (cy - y) / R                         # para o núcleo
        tx, ty = -math.sin(th), -math.cos(th)                       # tangente anti-horária na tela
        kf = smooth((t - self.F_ON) / 0.6)
        pf = pulso(t, self.EQ1 + 0.7, 0.15, 0.9) + pulso(t, self.VOO_F[0] + self.VOO_F[1], 0.15, 1.0)
        if kf > 0:
            x0, y0 = x + ux * (R_E + 4), y + uy * (R_E + 4)
            L = self.LF * kf
            seta_brilho(cr, x0, y0, x0 + ux * L, y0 + uy * L, GOLD, 1.0, 5.0, 20, 1.0 + 2.0 * pf)
        kv = smooth((t - self.V_ON) / 0.6)
        pv = pulso(t, self.VOO_A[0] + self.VOO_A[1], 0.15, 1.0)
        if kv > 0:
            x0, y0 = x + tx * (R_E + 4), y + ty * (R_E + 4)
            L = self.LV * kv
            seta_brilho(cr, x0, y0, x0 + tx * L, y0 + ty * L, TEAL, 1.0, 5.0, 20, 1.0 + 2.0 * pv)

    def equacoes(self, cr, t):
        # linha 1: F = ma (entra subindo), esmaece no fim
        a1 = smooth((t - self.EQ1) / 0.7) * (1 - 0.62 * smooth((t - self.DIM) / 0.8))
        g1 = 1.5 * pulso(t, self.EQ1 + 0.7, 0.15, 0.9)
        self.eq1.draw(cr, self.XE, self.Y1 + 10 * (1 - smooth((t - self.EQ1) / 0.7)), "c", a1,
                      termos={"F": dict(glow=g1)})
        # linha 2: termos que já chegaram
        e2 = self.eq2
        def pousado(t0, d): return t >= t0 + d
        gl = 1.2 * pulso(t, self.BRILHA, 0.5, 1.0)
        fixo = set()
        if pousado(*self.VOO_F): fixo |= set(self.G_FC)
        if pousado(*self.VOO_M): fixo |= {"m2"}
        if pousado(*self.VOO_A): fixo |= set(self.G_ACC)
        a_eq = smooth((t - self.VOO_M[0]) / 0.6)
        termos = {"eq2": dict(a=a_eq)}
        for g, (t0, d) in ((self.G_FC, self.VOO_F), (self.G_ACC, self.VOO_A)):
            termos.update(e2.grupo(g, glow=1.5 * pulso(t, t0 + d, 0.1, 0.9)))
        e2.draw(cr, *self.p2, a=1.0, so=fixo | {"eq2"}, termos=termos, glow=gl)
        # voos
        for idA, idB, (t0, d), mesmo in (("F", self.G_FC, self.VOO_F, False), ("m", "m2", self.VOO_M, True),
                                         ("a", self.G_ACC, self.VOO_A, False)):
            if t0 <= t < t0 + d:
                voar(cr, self.eq1, idA, self.p1, e2, idB, self.p2, smooth((t - t0) / d), 1.0, glow=0.6, mesmo=mesmo)

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 1.0), lambda: self.atomo(cr, t))
        self.equacoes(cr, t)


MODOS = {"raios": Raios, "raios_sem_rotulos": lambda: Raios(False), "forca": Forca}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
