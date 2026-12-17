"""Modelo de Bohr quantitativo — raios e energias (cenas 9 a 16). Estilo com brilho, equações DENTRO do vídeo
(exceção à regra 2 aprovada para este bloco), tipografadas com estilo.tipo (Avenir Next Medium, cinza #6c6c6c
como as equações da edição; o π vem da Helvetica Neue). As cores ficam só nos elementos do átomo.

Modos:
    raios               9. intro: órbitas n = 1, 2, 3 e os raios r1, r2, r3 crescendo do núcleo, com rótulos
    raios_sem_rotulos   9 sem os rótulos r_n
    forca               10. força elétrica = força centrípeta, F = ma -> (1/4πε0) e²/r² = m v²/r
    momento             11. L = mvr = nħ (perspectiva; L contínuo trava em nħ) -> v = nħ/(mr)
    momento_raio        11+12 numa cadeia só (15 s): força, L = nħ, v, substituição, r = a0 n² (adotada)
    raio                12. v na equação da força -> r = (ε0h²/πme²) n² = a0 n²; órbitas a0, 4a0, 9a0
    estabilidade        13. a 4 com brilho + n = 1 em destaque: n = 0 -> r = 0; n = 1 -> r1 = a0
    energia             14. E = K + U com barras (U = -2K, E = -K) -> E = -(1/8πε0) e²/r
    niveis              15. En = -(me⁴/8ε0²h²)(1/n²) = -13,6 eV/n²; átomo n = 1..4 + diagrama de níveis

Uso (da raiz do repo):
    .venv/bin/python cenas/04_bohr/bohr_quant.py raios renders/04_bohr/bohr_9_raios.mp4
    .venv/bin/python cenas/04_bohr/bohr_quant.py forca previews/bq_forca --frames 3,9
"""
import sys, math
import numpy as np
import cairo
from estilo import *
from bohr import fade_group, eletron_em, pulso, painel, divisor
import bohr_brilho as BB

TAM, TAM2 = 80, 52                     # corpo da equação principal e das secundárias/rótulos
T_REF, R_REF = 3.0, 200.0              # período em r = 200 px; Kepler: T ∝ r^1.5 (T_n ∝ n^3)


def omega(r): return 2 * math.pi / (T_REF * (r / R_REF) ** 1.5)


def dir_tela(th): return math.cos(th), -math.sin(th)          # ângulo matemático (anti-horário) -> tela


def raio(cr, cx, cy, th, L, col, a=1.0, ponta=0.0, r0=R_ION):
    """Raio do núcleo até a distância L na direção th, com brilho; ponta > 0 acende a ponta (crescimento)."""
    if a <= 0.01 or L <= r0: return
    ux, uy = dir_tela(th)
    traco_brilho(cr, lambda: (cr.move_to(cx + ux * r0, cy + uy * r0), cr.line_to(cx + ux * L, cy + uy * L)),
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


# ------------------------------------------------------------------ utilidades de equação
EPS0 = lambda: Idx("ε", sub="0")


def fase(t, t0, d=0.7):
    """Entrada de um termo: fade + sobe 10 px. Devolve sobreposições para Equacao.draw(termos=...)."""
    k = smooth((t - t0) / d); return dict(a=k, dy=10 * (1 - k))


def alinhado(eq, X, y, id="eq"):
    """Posição (x, y, 'l') que põe o centro do termo id em x = X (alinha linhas pelo '=')."""
    cx, _ = eq.centro(id, 0.0, y, "l")
    return (X - cx, y, "l")


def voos(cr, t, eqA, posA, eqB, posB, lista, glow=0.6):
    """lista: [(idA, idB, t0, dur, mesmo)]. Desenha os voos em andamento; devolve os ids de B já pousados."""
    pous = set()
    for idA, idB, t0, d, mesmo in lista:
        if t >= t0 + d: pous |= {idB} if isinstance(idB, str) else set(idB)
        elif t >= t0: voar(cr, eqA, idA, posA, eqB, idB, posB, smooth((t - t0) / d), 1.0, glow=glow, mesmo=mesmo)
    return pous


def coulomb(id="Fc", rid="rA", den="r2"):
    """(1/4πε0)·e²/r² (den='r2') ou (1/4πε0)·e²/r (den='r')."""
    r = Idx(T("r", id=rid), sup="2") if den == "r2" else T("r", id=rid)
    return Seq(Frac("1", Seq("4π", EPS0())), Frac(Idx("e", sup="2"), r), id=id)


def tick_h(cr, x, y, a, w=13):
    if a <= 0.01: return
    cr.set_source_rgba(*NAVY, a); cr.set_line_width(3); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x - w, y); cr.line_to(x + w, y); cr.stroke()


# ------------------------------------------------------------------ 11. L = mvr = nħ
class Momento:
    """Átomo em perspectiva (como na 6): r (gira com o elétron), v (tangente) e L (vertical, ⊥ ao plano).
    Primeiro a órbita 'respira' (r contínuo, L ∝ √r contínuo); depois trava em n = 2: ticks a cada ħ,
    órbita estacionária. Equações: L = mvr -> L = mvr = nħ -> v = nħ/(mr) (termos voam)."""
    DUR = 15.0
    CX, CY, K, R = 470.0, 650.0, 0.30, 300.0
    U, N = 95.0, 2                                 # px por ħ no vetor L; n do estado travado
    TH0, LV = math.radians(-60), 150.0
    XQ, Y1, Y2 = 1330.0, 360.0, 640.0              # x do 1º "=" e linhas das equações
    R_ON, V_ON, L_ON, EQ1 = 1.0, 1.8, 2.6, 3.4
    RESP = (3.0, 5.4)                              # janela em que r (e L) variam continuamente
    TRAVA, CAUDA, VOO, DIM, BRILHA = 5.6, 6.5, 8.4, 11.2, 11.8

    def __init__(self):
        self.w = omega(self.R)
        self.eq1 = Equacao(Seq(T("L", id="L"), T(" = ", id="eq"), T("m", id="m"), T("v", id="v"), T("r", id="r"),
                               T(" = ", id="eq2"), T("n", id="n"), T("ħ", id="hb")), TAM)
        self.eq2 = Equacao(Seq(T("v", id="v"), T(" = ", id="eq"),
                               Frac(Seq(T("n", id="n"), T("ħ", id="hb")), Seq(T("m", id="m"), T("r", id="r")),
                                    id="fr")), TAM)
        self.p1 = alinhado(self.eq1, self.XQ, self.Y1); self.p2 = alinhado(self.eq2, self.XQ, self.Y2)

    def raio_t(self, t):
        a, b = self.RESP
        if t < a: return self.R
        amp = 55 * smooth((t - a) / 0.6) * (1 - smooth((t - (b - 0.4)) / 0.8))
        return self.R + amp * math.sin(2 * math.pi * (t - a) / 2.4)

    def proj(self, r, th): return self.CX + r * math.cos(th), self.CY - self.K * r * math.sin(th)

    def atomo(self, cr, t):
        cx, cy, K = self.CX, self.CY, self.K
        r = self.raio_t(t); th = self.TH0 + self.w * t
        m = smooth((t - self.TRAVA) / 0.8)
        orbita(cr, cx, cy, r, 0.42 * (1 - m), k=K)
        orbita_estacionaria(cr, cx, cy, self.R, COR_NIVEL[self.N], 0.95 * m, 4.0, k=K)
        h = pulso(t, self.TRAVA + 0.8, 0.15, 1.0)
        if h > 0:
            halo_traco(cr, lambda: (cr.save(), cr.translate(cx, cy), cr.scale(1, K), cr.new_sub_path(),
                                    cr.arc(0, 0, self.R, 0, 2 * math.pi), cr.restore()), COR_NIVEL[self.N], h, 4.0)
        x, y = self.proj(r, th)
        longe = math.sin(th) > 0

        def el():
            rastro_curvo(cr, [self.proj(r, u) for u in np.linspace(th - 0.24 * self.w, th, 14)])
            electron(cr, x, y)
        kr = smooth((t - self.R_ON) / 0.6)
        pr = pulso(t, self.VOO + 2.3, 0.15, 1.0)
        if kr > 0:
            ex, ey = cx + (x - cx) * kr, cy + (y - cy) * kr
            traco_brilho(cr, lambda: (cr.move_to(cx, cy), cr.line_to(ex, ey)), NAVY, 1.0, 3.0, 1.0 + 2.0 * pr)
        if longe: el()
        ion(cr, cx, cy)
        kl = smooth((t - self.L_ON) / 0.7)
        if kl > 0:
            y0 = cy - R_ION - 4
            Lh = self.N * math.sqrt(r / self.R)                      # órbita circular coulombiana: L ∝ √r
            pl = pulso(t, self.TRAVA + 0.8, 0.15, 1.0) + pulso(t, self.CAUDA + 0.7, 0.15, 1.0)
            at = smooth((t - self.TRAVA) / 0.8)
            for k in range(1, self.N + 1): tick_h(cr, cx, y0 - self.U * k, at * 0.9)
            seta_brilho(cr, cx, y0, cx, y0 - self.U * Lh * kl, NAVY, 1.0, 5.0, 22, 1.0 + 2.0 * pl)
        if not longe: el()
        kv = smooth((t - self.V_ON) / 0.6)
        pv = pulso(t, self.VOO + 1.2, 0.15, 1.0)
        if kv > 0:
            vx, vy = -math.sin(th), -K * math.cos(th)               # tangente no plano, projetada
            n_ = math.hypot(vx, vy)
            x0, y0 = x + vx / n_ * (R_E + 4), y + vy / n_ * (R_E + 4)
            seta_brilho(cr, x0, y0, x0 + vx * self.LV * kv, y0 + vy * self.LV * kv, TEAL, 1.0, 5.0, 20, 1.0 + 2.0 * pv)

    def equacoes(self, cr, t):
        e1, e2 = self.eq1, self.eq2
        ter = e1.grupo(("L", "eq", "m", "v", "r"), **fase(t, self.EQ1))
        ter.update(e1.grupo(("eq2", "n", "hb"), **fase(t, self.CAUDA)))
        ter["hb"]["glow"] = ter["n"]["glow"] = 1.5 * pulso(t, self.CAUDA + 0.7, 0.15, 0.9)
        e1.draw(cr, *self.p1, a=1 - 0.62 * smooth((t - self.DIM) / 0.8), termos=ter)
        V = self.VOO
        pous = voos(cr, t, e1, self.p1, e2, self.p2, [("v", "v", V, 1.2, True), ("n", "n", V + 0.5, 1.2, True),
                    ("hb", "hb", V + 0.6, 1.2, True), ("m", "m", V + 0.9, 1.3, True), ("r", "r", V + 1.0, 1.3, True)])
        e2.draw(cr, *self.p2, so=pous | {"eq", "fr"}, termos=e2.grupo(("eq", "fr"), **fase(t, V + 1.2)),
                glow=1.2 * pulso(t, self.BRILHA, 0.5, 1.0))

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 1.0), lambda: self.atomo(cr, t))
        self.equacoes(cr, t)


# ------------------------------------------------------------------ 12. r = a0 n²
class Raio:
    """Dados no alto (52 px): a equação da força (10) e v = nħ/(mr) (11). Eles se juntam em
    (1/4πε0)e²/r² = m n²ħ²/(m²r³), que leva a r = (ε0h²/πme²) n² = a0 n²; a0 ≈ 52,9 pm.
    Átomo: órbita genérica pontilhada; no fim, as órbitas a0, 4a0, 9a0 nascem com raios e rótulos."""
    DUR = 15.5
    CX, CY, A0, R_GEN = 480.0, 560.0, 45.0, 250.0        # 45 px por a0
    TH = {1: math.radians(130), 2: math.radians(45), 3: math.radians(-25)}
    X0F, X0V, Y0 = 1250.0, 1700.0, 190.0
    XQ1, Y1, X2, Y2 = 1460.0, 420.0, 1120.0, 660.0
    VOO1, LIN2, CAUDA, ATOMO = 2.2, 5.4, 7.4, 9.4

    def __init__(self):
        self.eF = Equacao(Seq(coulomb(), T(" = ", id="eq"), T("m", id="m"),
                              Frac(Idx("v", sup="2"), "r", id="acc")), TAM2)
        self.eV = Equacao(Seq(T("v", id="v"), T(" = ", id="eqv"),
                              Frac(Seq("n", "ħ"), Seq("m", "r"), id="fr")), TAM2)
        self.e1 = Equacao(Seq(coulomb(), T(" = ", id="eq"), T("m", id="m"),
                              Frac(Seq(Idx("n", sup="2"), Idx("ħ", sup="2")), Seq(Idx("m", sup="2"), Idx("r", sup="3")),
                                   id="sub")), TAM)
        self.e2 = Equacao(Seq(T("r", id="r"), T(" = ", id="eq"),
                              Frac(Seq(EPS0(), Idx("h", sup="2")), Seq("π", "m", Idx("e", sup="2")), id="cte"),
                              Idx("n", sup="2", id="n2"), T(" = ", id="eqa"), Idx("a", sub="0", id="a0"),
                              Idx("n", sup="2", id="n2b")), TAM)
        self.e3 = Equacao(Seq(Idx("a", sub="0"), " ≈ ", T("52,9 pm", it=False)), TAM2)
        self.pF, self.pV = (self.X0F, self.Y0, "c"), (self.X0V, self.Y0, "c")
        self.p1 = alinhado(self.e1, self.XQ1, self.Y1); self.p2 = (self.X2, self.Y2, "l")
        self.p3 = (self.e2.centro("a0", *self.p2)[0] + 40, self.Y2 + 165, "c")
        self.lab = {1: Equacao(Idx("a", sub="0"), TAM2),
                    2: Equacao(Seq("4", Idx("a", sub="0")), TAM2), 3: Equacao(Seq("9", Idx("a", sub="0")), TAM2)}
        self.pos_lab = {}
        for n, th in self.TH.items():
            r = self.A0 * n * n
            d = 2.05 * self.A0 if n == 1 else (self.A0 * (n - 1) ** 2 + r) / 2
            ux, uy = dir_tela(th); nx, ny = -math.sin(th), -math.cos(th)
            self.pos_lab[n] = (self.CX + ux * d + nx * 40, self.CY + uy * d + ny * 40)
        self.t_orb = {n: self.ATOMO + 0.4 + 0.8 * (n - 1) for n in (1, 2, 3)}

    def atomo(self, cr, t):
        cx, cy = self.CX, self.CY
        sai = 1 - smooth((t - self.ATOMO) / 0.6)
        orbita(cr, cx, cy, self.R_GEN, 0.42 * sai)
        for n in (1, 2, 3):
            r, t0 = self.A0 * n * n, self.t_orb[n]
            orbita_estacionaria(cr, cx, cy, r, COR_NIVEL[n], 0.95, 4.0, frac=smooth((t - t0) / 0.8))
            halo_circ(cr, cx, cy, r, COR_NIVEL[n], 0.9 * pulso(t, t0 + 1.4, 0.12, 1.0))
            k = smooth((t - t0 - 0.8) / 0.6)
            if k > 0:
                raio(cr, cx, cy, self.TH[n], R_ION + (r - R_ION) * k, COR_NIVEL[n], 1.0, 1 - smooth((t - t0 - 1.4) / 0.4))
                o = fase(t, t0 + 1.5, 0.5); x, y = self.pos_lab[n]
                self.lab[n].draw(cr, x, y + o["dy"], "c", o["a"])
        ion(cr, cx, cy)
        w = omega(self.R_GEN)
        eletron_em(cr, cx, cy, self.R_GEN, math.radians(100) + w * t, w, sai, 1.0, t + 1)
        t_in = self.t_orb[3] + 1.6
        if t >= t_in:                                   # reaparece em n = 2 (troca sem fóton: só brilho suave)
            r2 = self.A0 * 4; w2 = omega(r2); th = math.radians(200) + w2 * (t - t_in)
            BB.reaparece(cr, cx + r2 * math.cos(th), cy - r2 * math.sin(th), t - t_in, COR_NIVEL[2])
            k = smooth((t - t_in) / 0.4)
            eletron_em(cr, cx, cy, r2, th, w2, k, 0.6 + 0.4 * k, t - t_in)

    def equacoes(self, cr, t):
        dim0 = 1 - 0.62 * smooth((t - 5.0) / 0.8)
        self.eF.draw(cr, *self.pF, a=dim0, termos=self.eF.grupo(self.eF.ids(), **fase(t, 0.6)))
        self.eV.draw(cr, *self.pV, a=dim0, termos=self.eV.grupo(self.eV.ids(), **fase(t, 1.1)))
        V = self.VOO1
        pous = voos(cr, t, self.eF, self.pF, self.e1, self.p1, [(("Fc", "rA"), ("Fc", "rA"), V, 1.3, True),
                    ("eq", "eq", V + 0.4, 1.0, True), ("m", "m", V + 0.6, 1.0, True)])
        pous |= voos(cr, t, self.eV, self.pV, self.e1, self.p1, [(self.eV.ids()[2:], "sub", V + 1.0, 1.4, False)])
        self.e1.draw(cr, *self.p1, a=1 - 0.62 * smooth((t - 6.4) / 0.8), so=pous,
                     termos={"sub": dict(glow=1.5 * pulso(t, V + 2.4, 0.1, 0.9))})
        e2 = self.e2
        ter = e2.grupo(("r", "eq", "cte", "n2"), **fase(t, self.LIN2, 0.8))
        ter.update(e2.grupo(("eqa",), **fase(t, self.CAUDA)))
        ter["n2"]["glow"] = 1.5 * pulso(t, self.LIN2 + 1.4, 0.15, 0.9)
        pous2 = voos(cr, t, e2, self.p2, e2, self.p2, [("cte", "a0", self.CAUDA + 0.2, 1.3, False),
                                                       ("n2", "n2b", self.CAUDA + 0.6, 1.1, True)])
        g = max(pulso(t, self.t_orb[n] + 1.4, 0.12, 0.9) for n in (1, 2, 3))
        ter.update(e2.grupo(("a0", "n2b"), glow=1.5 * g))
        e2.draw(cr, *self.p2, so={"r", "eq", "cte", "n2", "eqa"} | pous2, termos=ter)
        o = fase(t, self.CAUDA + 2.0)
        self.e3.draw(cr, self.p3[0], self.p3[1] + o["dy"], "c", o["a"])

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 0.8), lambda: self.atomo(cr, t))
        self.equacoes(cr, t)


# ------------------------------------------------------------------ 13. estabilidade: n = 0 não existe
class Estab(BB.Estabilidade):
    """A 4 com brilho (0–14 s, idêntica) + 7 s: o elétron passa para n = 1 (some e reaparece), n = 2 e 3
    esmaecem, r1 cresce. Abaixo dos painéis: n = 0 -> r = 0 (o colapso) e n = 1 -> r1 = a0."""
    DUR = 21.0
    T_SW, FO, GAP, T1 = 14.2, 0.4, 0.2, 0.6
    TH_R1 = math.radians(135)
    YQ = 990.0

    def __init__(self):
        super().__init__()
        self.b1 = BB.AtomoBohrB(1440, 540, self.RN[0], self.T1)
        self.eqL = Equacao(Seq("n = 0", " → ", "r = 0"), TAM2)
        self.eqR = Equacao(Seq("n = 1", " → ", Idx("r", sub="1"), " = ", Idx("a", sub="0")), TAM2)

    def draw(self, cr, t):
        CX, CY = 1440, 540
        t_in = self.T_SW + self.FO + self.GAP

        def esq(): self.cl.draw(cr, t, 0.0)

        def dir_():
            dim = 1 - 0.68 * smooth((t - 15.0) / 0.8)
            for n, r in enumerate(self.RN, 1):
                orbita_estacionaria(cr, CX, CY, r, COR_NIVEL[n], 0.95 * (dim if n > 1 else 1.0), 4.0)
            halo_circ(cr, CX, CY, self.RN[0], COR_NIVEL[1], 0.9 * pulso(t, 15.4, 0.15, 1.2))
            k = smooth((t - 15.6) / 0.5)
            if k > 0: raio(cr, CX, CY, self.TH_R1, R_ION + (self.RN[0] - R_ION) * k, COR_NIVEL[1], 1.0,
                           1 - smooth((t - 16.1) / 0.4))
            ion(cr, CX, CY)
            fade_group(cr, 1 - smooth((t - self.T_SW) / self.FO),
                       lambda: self.bo.draw(cr, t, 0.0, nucleo=False, orbitas=False))
            if t >= t_in:
                BB.reaparece(cr, *self.b1.xy(t), t - t_in, COR_NIVEL[1])
                fade_group(cr, smooth((t - t_in) / self.FO), lambda: self.b1.draw(cr, t, 0.0, nucleo=False, orbitas=False))

        def f(): painel(cr, 0, esq); painel(cr, 960, dir_); divisor(cr)
        fade_group(cr, smooth(t / 0.8), f)
        for eq, x, t0 in ((self.eqL, 480, 16.4), (self.eqR, 1440, 17.4)):
            o = fase(t, t0); eq.draw(cr, x, self.YQ + o["dy"], "c", o["a"])


# ------------------------------------------------------------------ 14. E = K + U
def barra(cr, x, y0, y1, col, a=1.0, w=64.0, glow=1.0):
    """Barra de energia de y0 (base) a y1, com halo suave."""
    if a <= 0.01 or abs(y1 - y0) < 1: return
    top, h = min(y0, y1), abs(y1 - y0)
    for pad, al in ((10, 0.06 * glow), (5, 0.12 * glow)):
        rrect(cr, x - w / 2 - pad, top - pad, w + 2 * pad, h + 2 * pad, min(8 + pad, (h + 2 * pad) / 2))
        cr.set_source_rgba(*col, a * al); cr.fill()
    rrect(cr, x - w / 2, top, w, h, min(8, h / 2)); cr.set_source_rgba(*col, a * 0.92); cr.fill()


class Energia:
    """Átomo (órbita genérica, v em teal e r em navy) + barras: K (teal, +), U (dourada, −2K), E = K + U (navy, −K).
    E = ½mv² − (1/4πε0)e²/r; com mv² = (1/4πε0)e²/r (a 10 vezes r): E = −(1/8πε0)e²/r. Na coluna E,
    uma cópia de U recebe a cópia de K, que cancela metade dela; o que sobra é E."""
    DUR = 16.5
    CX, CY, R, TH0, LV = 360.0, 540.0, 210.0, math.radians(80), 130.0
    YB, XK, XU, XE, HK = 520.0, 740.0, 860.0, 980.0, 110.0     # virial: U = −2K, E = −K (exato, órbita circular)
    XC, Y1, Y2, Y3, Y4 = 1470.0, 300.0, 770.0, 530.0, 950.0      # Y2: lembrete (abaixo), Y3: resultado
    EQK, BK, EQU, BU, LEMBRA, VOO, SOMA = 1.8, 2.6, 4.0, 4.8, 6.6, 7.6, 7.8

    def __init__(self):
        self.w = omega(self.R)
        self.e1 = Equacao(Seq(T("E", id="E"), T(" = ", id="eq"), Seq(Frac("1", "2"), "m", Idx("v", sup="2"), id="K"),
                              Seq(T(" − "), Frac("1", Seq("4π", EPS0())), Frac(Idx("e", sup="2"), "r"), id="U")), TAM)
        self.e2 = Equacao(Seq("m", Idx("v", sup="2"), " = ", Frac("1", Seq("4π", EPS0())), Frac(Idx("e", sup="2"), "r")), TAM2)
        self.e3 = Equacao(Seq(T("E", id="E"), T(" = ", id="eq"),
                              Seq(T("−"), Frac("1", Seq("8π", EPS0())), Frac(Idx("e", sup="2"), "r"), id="rhs")), TAM)
        self.e4 = Equacao(Seq("E = −K = ", Frac("U", "2")), TAM2)
        self.p1, self.p3 = (self.XC, self.Y1, "c"), (self.XC, self.Y3, "c")

    def atomo(self, cr, t):
        cx, cy, R = self.CX, self.CY, self.R
        orbita(cr, cx, cy, R)
        th = self.TH0 + self.w * t
        x, y = cx + R * math.cos(th), cy - R * math.sin(th)
        pr = pulso(t, self.BU + 1.0, 0.15, 1.0)
        traco_brilho(cr, lambda: (cr.move_to(cx, cy), cr.line_to(x, y)), NAVY, 1.0, 3.0, 1.0 + 2.0 * pr)
        ion(cr, cx, cy)
        eletron_em(cr, cx, cy, R, th, self.w, 1.0, 1.0, t + 1)
        tx, ty = -math.sin(th), -math.cos(th)
        pv = pulso(t, self.BK + 0.8, 0.15, 1.0)
        x0, y0 = x + tx * (R_E + 4), y + ty * (R_E + 4)
        seta_brilho(cr, x0, y0, x0 + tx * self.LV, y0 + ty * self.LV, TEAL, 1.0, 5.0, 20, 1.0 + 2.0 * pv)

    def barras(self, cr, t):
        YB, HK = self.YB, self.HK
        dashed_line(cr, [(self.XK - 60, YB), (self.XE + 60, YB)], NAVY, 0.45 * smooth((t - 1.0) / 0.6), 2)
        kK = smooth((t - self.BK) / 0.8); kU = smooth((t - self.BU) / 1.0)
        barra(cr, self.XK, YB, YB - HK * kK, TEAL, 1.0, glow=1 + 2 * pulso(t, self.BK + 0.8, 0.15, 1.0))
        barra(cr, self.XU, YB, YB + 2 * HK * kU, GOLD, 1.0, glow=1 + 2 * pulso(t, self.BU + 1.0, 0.15, 1.0))
        # coluna E: cópia de U; a cópia de K pousa (opaca) sobre a metade de baixo e as duas encolhem juntas
        # (cancelamento); a metade de cima vira E por uma "cortina" navy de cima para baixo (sem misturar cores)
        S = self.SOMA
        aU = smooth((t - S) / 0.6)
        f = smooth((t - (S + 1.7)) / 0.7)                  # cancelamento: altura da parte de baixo -> 0
        c = smooth((t - (S + 2.3)) / 0.7)                  # cortina navy
        pe = pulso(t, S + 3.0, 0.15, 1.0)
        yc = YB + HK
        if aU > 0:
            barra(cr, self.XE, YB, yc, GOLD, aU)
            if f < 1: barra(cr, self.XE, yc, yc + HK * (1 - f), GOLD, aU)
            if c > 0: barra(cr, self.XE, YB, YB + HK * c, NAVY, 1.0, glow=1 + 2 * pe)
        kv = smooth((t - (S + 0.6)) / 1.0)
        if kv > 0 and f < 1:
            dx, dy = (self.XE - self.XK) * kv, 2 * HK * kv
            y0, y1 = YB - HK + dy, YB + dy                  # pousa em [yc, yc + HK]
            if kv >= 1: y1 = yc + HK * (1 - f)
            rrect(cr, self.XK + dx - 32, min(y0, y1), 64, abs(y1 - y0), min(8, abs(y1 - y0) / 2))
            cr.set_source_rgba(*TEAL, 1.0); cr.fill()
        g = smooth((t - (S + 3.0)) / 0.6)
        if g > 0:
            curva(cr, [(self.XU - 50, YB + HK), (self.XE + 50, YB + HK)], 0.5 * g, 2.0, (3, 8))

    def equacoes(self, cr, t):
        e1 = self.e1
        dim = 1 - 0.62 * smooth((t - 10.4) / 0.8)
        ter = e1.grupo(("E", "eq", "K"), **fase(t, self.EQK)); ter.update(e1.grupo(("U",), **fase(t, self.EQU)))
        ter["K"]["glow"] = 1.5 * pulso(t, self.BK + 0.8, 0.15, 0.9)
        ter["U"]["glow"] = 1.5 * pulso(t, self.BU + 1.0, 0.15, 0.9)
        e1.draw(cr, *self.p1, a=dim, termos=ter)
        o = fase(t, self.LEMBRA)
        self.e2.draw(cr, self.XC, self.Y2 + o["dy"], "c", o["a"] * dim)
        V = self.VOO
        pous = voos(cr, t, e1, self.p1, self.e3, self.p3, [("E", "E", V, 1.0, True), ("eq", "eq", V + 0.1, 1.0, True),
                                                            (("K", "U"), "rhs", V + 0.2, 1.5, False)])
        self.e3.draw(cr, *self.p3, so=pous, termos={"rhs": dict(glow=1.5 * pulso(t, V + 1.7, 0.1, 0.9))})
        o = fase(t, 11.2)
        self.e4.draw(cr, self.XC, self.Y4 + o["dy"], "c", o["a"])

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 1.0), lambda: self.atomo(cr, t))
        self.barras(cr, t)
        self.equacoes(cr, t)


# ------------------------------------------------------------------ 15. En = −13,6 eV/n²
class Niveis:
    """Átomo n = 1..4 (24 px por a0, núcleo reduzido) + diagrama de níveis a 60 px/eV (E = 0 em y = 150).
    E = −(1/8πε0)e²/r e r = a0n² viram En = −(me⁴/8ε0²h²)(1/n²) = −13,6 eV/n²; cada nível acende junto com a
    órbita de mesmo n; n = 5..9 aparecem fracos, acumulando perto de E = 0."""
    DUR = 16.5
    CX, CY, A0, R_NUC, T1 = 420.0, 560.0, 24.0, 10.0, 1.2
    XL0, XL1, YE0, S = 900.0, 1160.0, 150.0, 60.0
    XC, YA, YBq, YCq = 1540.0, 190.0, 450.0, 720.0
    VOO1, VOO2, NIV = 2.4, 5.2, 7.4

    def __init__(self):
        self.eA1 = Equacao(Seq(T("E", id="E"), T(" = ", id="eq"),
                               Seq(T("−"), Frac("1", Seq("8π", EPS0())), Frac(Idx("e", sup="2"), "r"), id="rhs")), TAM2)
        self.eA2 = Equacao(Seq(T("r", id="r"), T(" = ", id="eq"), Idx("a", sub="0", id="a0"), Idx("n", sup="2", id="n2")), TAM2)
        self.eB = Equacao(Seq(Idx("E", sub="n", id="En"), T(" = ", id="eq"),
                              Seq(T("−"), Frac(Seq("m", Idx("e", sup="4")),
                                               Seq("8", Idx("ε", sub="0", sup="2"), Idx("h", sup="2"))), id="cte"),
                              Frac("1", Idx("n", sup="2"), id="inv")), TAM)
        self.eC = Equacao(Seq(Idx("E", sub="n", id="En"), T(" = ", id="eq"), T("−", id="c"),
                              Frac(T("13,6 eV", it=False, id="c"), Idx("n", sup="2", id="d"), id="d")), TAM)
        self.pA1, self.pA2 = (1370.0, self.YA, "c"), (1760.0, self.YA, "c")
        self.pB, self.pC = (self.XC, self.YBq, "c"), (self.XC, self.YCq, "c")
        self.t_n = {n: self.NIV + 1.2 * (n - 1) for n in (1, 2, 3, 4)}

    def yE(self, n): return self.YE0 + self.S * 13.6 / n ** 2

    def atomo(self, cr, t):
        cx, cy = self.CX, self.CY
        for n in (1, 2, 3, 4):
            r = self.A0 * n * n
            orbita_estacionaria(cr, cx, cy, r, COR_NIVEL[n], 0.95, 4.0, frac=smooth((t - 0.2 - 0.25 * (n - 1)) / 1.0))
            halo_circ(cr, cx, cy, r, COR_NIVEL[n], 0.9 * pulso(t, self.t_n[n] + 0.4, 0.15, 1.0))
        ion(cr, cx, cy, self.R_NUC)
        w = 2 * math.pi / self.T1
        eletron_em(cr, cx, cy, self.A0, math.radians(90) + w * t, w, smooth((t - 1.0) / 0.5), 1.0, t - 1.0)

    def diagrama(self, cr, t):
        dashed_line(cr, [(self.XL0 - 20, self.YE0), (self.XL1 + 20, self.YE0)], NAVY, 0.45 * smooth((t - 1.0) / 0.6), 2)
        for n in (1, 2, 3, 4):
            t0 = self.t_n[n]
            nivel(cr, self.XL0, self.XL1, self.yE(n), COR_NIVEL[n], 1.0, 5.0, 1.0 + 2.0 * pulso(t, t0 + 0.4, 0.15, 1.0),
                  frac=smooth((t - t0) / 0.8))
        k = smooth((t - (self.t_n[4] + 1.2)) / 0.8)
        for n in range(5, 10): nivel(cr, self.XL0, self.XL1, self.yE(n), COR_NIVEL[5], 0.9, 3.0, 0.5, frac=k)
        ponto(cr, self.XL0 + 40, self.yE(1) - 2, smooth((t - (self.t_n[1] + 0.6)) / 0.5))

    def equacoes(self, cr, t):
        dA = 1 - 0.62 * smooth((t - 4.8) / 0.8)
        self.eA1.draw(cr, *self.pA1, a=dA, termos=self.eA1.grupo(self.eA1.ids(), **fase(t, 1.0)))
        self.eA2.draw(cr, *self.pA2, a=dA, termos=self.eA2.grupo(self.eA2.ids(), **fase(t, 1.4)))
        V = self.VOO1
        pous = voos(cr, t, self.eA1, self.pA1, self.eB, self.pB, [("E", "En", V, 1.2, False), ("eq", "eq", V + 0.1, 1.1, True),
                                                                  ("rhs", "cte", V + 0.3, 1.5, False)])
        pous |= voos(cr, t, self.eA2, self.pA2, self.eB, self.pB, [(("a0", "n2"), "inv", V + 0.6, 1.5, False)])
        self.eB.draw(cr, *self.pB, a=1 - 0.62 * smooth((t - 7.0) / 0.8), so=pous)
        V = self.VOO2
        pous = voos(cr, t, self.eB, self.pB, self.eC, self.pC, [("En", "En", V, 1.0, True), ("eq", "eq", V + 0.1, 1.0, True),
                                                                ("cte", "c", V + 0.2, 1.4, False), ("inv", "d", V + 0.4, 1.4, False)])
        g = max(pulso(t, self.t_n[n] + 0.4, 0.15, 0.9) for n in (1, 2, 3, 4))
        self.eC.draw(cr, *self.pC, so=pous, termos={"d": dict(glow=1.5 * g)})

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 0.8), lambda: (self.atomo(cr, t), self.diagrama(cr, t)))
        self.equacoes(cr, t)


# ------------------------------------------------------------------ 11+12. L = nħ e r = a0 n² numa cadeia só (15 s)
class MomentoRaio:
    """Cadeia de equações sem pausa (quem quiser acompanhar as contas pausa o vídeo). A equação atual fica sempre
    no centro vertical da metade direita; as anteriores sobem e esmaecem (1 -> 0,4 -> 0,15 -> some).
    Os termos voam de uma equação para a seguinte. Fim: r = a0 n² em evidência, sozinha, e as órbitas a0, 4a0, 9a0.
    Átomo: igual ao da 10 (F, v, r); cada seta pulsa quando o termo dela aparece na equação."""
    DUR = 15.0
    CX, CY, R_GEN, A0 = 480.0, 540.0, 250.0, 45.0
    TH0, LF, LV = math.radians(60), 96.0, 150.0
    TH = {1: math.radians(130), 2: math.radians(45), 3: math.radians(-25)}
    XC, YC, DY, TAM_F = 1420.0, 540.0, 210.0, 104
    # entrada de cada equação (início do voo, ou do fade para as que entram como fato)
    T_IN = [0.3, 1.5, 2.9, 4.1, 5.7, 7.1, 8.5]          # L, v, força, substituição, r(ħ), r(h), r = a0 n²
    LIMPA, ORB = 9.6, 10.1

    def __init__(self):
        Sq = Seq
        E = []
        E.append(Equacao(Sq(T("L", id="L"), T(" = ", id="eq"), T("m", id="m"), T("v", id="v"), T("r", id="r"),
                            T(" = ", id="eq2"), T("n", id="n"), T("ħ", id="hb")), TAM))                       # 0 L
        E.append(Equacao(Sq(T("v", id="v"), T(" = ", id="eq"),
                            Frac(Sq(T("n", id="n"), T("ħ", id="hb")), Sq(T("m", id="m"), T("r", id="r")), id="fr")),
                         TAM))                                                                                # 1 v
        E.append(Equacao(Sq(coulomb(), T(" = ", id="eq"), T("m", id="m"),
                            Frac(Idx(T("v", id="v"), sup="2"), T("r", id="rB"), id="acc")), TAM))          # 2 força
        E.append(Equacao(Sq(coulomb(), T(" = ", id="eq"), T("m", id="m"),
                            Frac(Sq(Idx("n", sup="2"), Idx("ħ", sup="2")), Sq(Idx("m", sup="2"), Idx("r", sup="3")),
                                 id="sub")), TAM))                                                            # 3 subst.
        E.append(Equacao(Sq(T("r", id="r"), T(" = ", id="eq"),
                            Frac(Sq("4π", EPS0(), Idx("ħ", sup="2")), Sq("m", Idx("e", sup="2")), id="cte"),
                            Idx("n", sup="2", id="n2")), TAM))                                                 # 4 r(ħ)
        E.append(Equacao(Sq(T("r", id="r"), T(" = ", id="eq"),
                            Frac(Sq(EPS0(), Idx("h", sup="2")), Sq("π", "m", Idx("e", sup="2")), id="cte"),
                            Idx("n", sup="2", id="n2")), TAM))                                                 # 5 r(h)
        E.append(Equacao(Sq(T("r", id="r"), T(" = ", id="eq"), Idx("a", sub="0", id="cte"),
                            Idx("n", sup="2", id="n2")), self.TAM_F))                                          # 6 r = a0 n²
        self.E = E
        self.val = Equacao(Seq(Idx("a", sub="0"), " ≈ ", T("52,9 pm", it=False)), TAM2)
        ti = self.T_IN
        # voos: (eq origem, idA, idB, atraso, duração, mesmo)
        self.VOOS = {
            1: [(0, "v", "v", 0.0, 1.0, True), (0, "n", "n", 0.15, 1.0, True), (0, "hb", "hb", 0.2, 1.0, True),
                (0, "m", "m", 0.3, 1.0, True), (0, "r", "r", 0.35, 1.0, True)],
            3: [(2, ("Fc", "rA"), ("Fc", "rA"), 0.0, 1.1, True), (2, "eq", "eq", 0.1, 1.0, True),
                (2, "m", "m", 0.15, 1.0, True), (1, ("fr", "n", "hb", "m", "r"), "sub", 0.2, 1.2, False)],
            4: [(3, tuple(E[3].ids()) + (None,), tuple(E[4].ids()) + (None,), 0.0, 1.1, False)],
            5: [(4, "r", "r", 0.0, 1.0, True), (4, "eq", "eq", 0.0, 1.0, True), (4, "cte", "cte", 0.1, 1.0, False),
                (4, "n2", "n2", 0.2, 1.0, True)],
            6: [(5, "r", "r", 0.0, 1.1, True), (5, "eq", "eq", 0.0, 1.1, True), (5, "cte", "cte", 0.1, 1.2, False),
                (5, "n2", "n2", 0.2, 1.1, True)],
        }
        self.FADE_IN = {0: ti[0], 2: ti[2]}                  # equações que entram como fato (fade + sobe)
        self.FIXOS = {1: ("eq", "fr")}                       # termos que entram por fade junto com o voo
        self.t_orb = {n: self.ORB + 0.5 * (n - 1) for n in (1, 2, 3)}
        self.lab = {1: Equacao(Idx("a", sub="0"), TAM2), 2: Equacao(Seq("4", Idx("a", sub="0")), TAM2),
                    3: Equacao(Seq("9", Idx("a", sub="0")), TAM2)}
        self.pos_lab = {}
        for n, th in self.TH.items():
            r = self.A0 * n * n
            d = 2.05 * self.A0 if n == 1 else (self.A0 * (n - 1) ** 2 + r) / 2
            ux, uy = dir_tela(th); nx, ny = -math.sin(th), -math.cos(th)
            self.pos_lab[n] = (self.CX + ux * d + nx * 40, self.CY + uy * d + ny * 40)

    # ----- pilha de equações
    def k(self, i, t):
        """Quantas equações entraram depois da i (contínuo)."""
        return sum(smooth((t - self.T_IN[j]) / 0.6) for j in range(i + 1, len(self.E)))

    def pos(self, i, t): return (self.XC, self.YC - self.DY * self.k(i, t), "c")

    def alfa(self, i, t):
        k = self.k(i, t)
        a = float(np.interp(k, [0, 1, 2, 3], [1.0, 0.3, 0.12, 0.0]))
        if i < len(self.E) - 1: a *= 1 - smooth((t - self.LIMPA) / 0.6)   # no fim, só r = a0 n²
        return a

    def equacoes(self, cr, t):
        E = self.E
        for i, eq in enumerate(E):
            if t < self.T_IN[i]: break
            p, a = self.pos(i, t), self.alfa(i, t)
            if a <= 0.005: continue
            if i in self.FADE_IN:
                o = fase(t, self.FADE_IN[i], 0.6)
                eq.draw(cr, p[0], p[1] + o["dy"], "c", a * o["a"])
                continue
            pous = set()
            for src, idA, idB, dt, d, mesmo in self.VOOS[i]:
                t0 = self.T_IN[i] + dt
                if t >= t0 + d: pous |= {idB} if isinstance(idB, str) else set(idB)
                elif t >= t0:
                    voar(cr, E[src], idA, self.pos(src, t), eq, idB, p, smooth((t - t0) / d), 1.0,
                         glow=0.6, mesmo=mesmo)
            ter = {}
            for idf in self.FIXOS.get(i, ()):
                pous.add(idf); ter[idf] = fase(t, self.T_IN[i] + 0.4, 0.6)
            if i == len(E) - 1:                                  # r = a0 n²: brilho na chegada e a cada órbita
                g = pulso(t, self.T_IN[i] + 1.3, 0.1, 1.0) + max(pulso(t, self.t_orb[n] + 0.9, 0.12, 0.8) for n in (1, 2, 3))
                ter.update(eq.grupo(("cte", "n2"), glow=1.5 * min(g, 1.0)))
            eq.draw(cr, *p, a=a, so=pous, termos=ter)
        o = fase(t, self.LIMPA + 0.2, 0.6)
        self.val.draw(cr, self.XC, self.YC + 125 + o["dy"], "c", o["a"])

    # ----- átomo
    def atomo(self, cr, t):
        cx, cy, R = self.CX, self.CY, self.R_GEN
        sai = 1 - smooth((t - self.ORB) / 0.6)
        orbita(cr, cx, cy, R, 0.42 * sai)
        for n in (1, 2, 3):
            r, t0 = self.A0 * n * n, self.t_orb[n]
            orbita_estacionaria(cr, cx, cy, r, COR_NIVEL[n], 0.95, 4.0, frac=smooth((t - t0) / 0.6))
            halo_circ(cr, cx, cy, r, COR_NIVEL[n], 0.9 * pulso(t, t0 + 0.9, 0.12, 0.9))
            k = smooth((t - t0 - 0.5) / 0.4)
            if k > 0:
                raio(cr, cx, cy, self.TH[n], R_ION + (r - R_ION) * k, COR_NIVEL[n], 1.0, 1 - smooth((t - t0 - 0.9) / 0.4))
                o = fase(t, t0 + 0.9, 0.4); x, y = self.pos_lab[n]
                self.lab[n].draw(cr, x, y + o["dy"], "c", o["a"])
        ion(cr, cx, cy)
        w = omega(R); th = self.TH0 + w * t
        x, y = cx + R * math.cos(th), cy - R * math.sin(th)
        ti = self.T_IN
        if sai > 0.01:
            pr = pulso(t, ti[4] + 1.0, 0.15, 0.9)                       # r isolado
            def setas():
                ux, uy = (cx - x) / R, (cy - y) / R
                traco_brilho(cr, lambda: (cr.move_to(cx + ux * -R_ION, cy + uy * -R_ION), cr.line_to(x, y)), NAVY, 1.0, 3.0, 1.0 + 2.0 * pr)
                eletron_em(cr, cx, cy, R, th, w, 1.0, 1.0, t + 1)
                pf = pulso(t, ti[2] + 0.6, 0.15, 0.9) + pulso(t, ti[3] + 1.1, 0.15, 0.9)
                x0, y0 = x + ux * (R_E + 4), y + uy * (R_E + 4)
                seta_brilho(cr, x0, y0, x0 + ux * self.LF, y0 + uy * self.LF, GOLD, 1.0, 5.0, 20, 1.0 + 2.0 * pf)
                tx, ty = -math.sin(th), -math.cos(th)
                pv = pulso(t, ti[1] + 1.0, 0.15, 0.9)
                x0, y0 = x + tx * (R_E + 4), y + ty * (R_E + 4)
                seta_brilho(cr, x0, y0, x0 + tx * self.LV, y0 + ty * self.LV, TEAL, 1.0, 5.0, 20, 1.0 + 2.0 * pv)
            fade_group(cr, sai, setas)
            ion(cr, cx, cy)
        t_in = self.t_orb[3] + 1.0
        if t >= t_in:                                    # reaparece em n = 2 (troca sem fóton: só brilho suave)
            r2 = self.A0 * 4; w2 = omega(r2); th2 = math.radians(200) + w2 * (t - t_in)
            BB.reaparece(cr, cx + r2 * math.cos(th2), cy - r2 * math.sin(th2), t - t_in, COR_NIVEL[2])
            k = smooth((t - t_in) / 0.4)
            eletron_em(cr, cx, cy, r2, th2, w2, k, 0.6 + 0.4 * k, t - t_in)

    def draw(self, cr, t):
        fade_group(cr, smooth(t / 0.6), lambda: self.atomo(cr, t))
        self.equacoes(cr, t)


MODOS = {"raios": Raios, "raios_sem_rotulos": lambda: Raios(False), "forca": Forca, "momento": Momento,
         "raio": Raio, "momento_raio": MomentoRaio, "estabilidade": Estab, "energia": Energia, "niveis": Niveis}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
