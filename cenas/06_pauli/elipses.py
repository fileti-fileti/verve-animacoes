"""Vídeo 09 (Pauli), seção "Elétrons em órbitas elípticas", 2º parágrafo: a ideia de Bohr (círculo + elipse).
Sem texto no vídeo. Estilo com brilho; continua a p03 (estrutura_fina.py dubleto).

Modos:
    circ_elipse   p04. abre no último quadro da p03: a metade de Bohr sai; à esquerda, o átomo com a órbita circular
                       n = 2; uma cópia se achata na elipse de mesmo a (núcleo no foco). O elétron alterna entre elas
                       e o subnível correspondente pulsa (círculo = de cima, elipse = de baixo).
    relatividade  p05. lado a lado, mesma escala: círculo × elipse de mesmo a. Velocidades keplerianas reais (mesmo
                       período). Os níveis começam na mesma altura (sem relatividade, mesma energia); a "relatividade
                       liga": brilho ∝ v² no elétron e os níveis descem, a elipse 5× mais que o círculo.
    duas_linhas   p06. abre no último quadro da p04: as duas setas refazem a transição, cada uma com sua órbita
                       pulsando e seu pico na janela: uma elipse para cada círculo -> duas energias -> linha dupla.
    qual_elipse   p07. abre no último quadro da p06: elipses fantasmas de excentricidade contínua, cada uma com seu
                       nível; as setas viram leque e a previsão é uma banda larga, não dois picos (✗). Os fantasmas
                       somem e a elipse fica "respirando" (forma indeterminada).

Física:
    Elipse de mesmo n: mesmo semieixo a (mesma energia não relativística e mesmo período), b/a = k/n; n = 2, k = 1:
    e = 0,866, periélio a 0,134·a, v_p/v_c = √((1+e)/(1−e)) = 3,73. Real: v_c/c = α/2 = 0,0036, v_p/c ≈ 0,014.
    Correção relativística (Sommerfeld): ΔE(n, k) = −α²R/n⁴ (n/k − 3/4): n = 2, k = 2 −0,091; k = 1 −0,456 cm⁻¹
    (razão 1 : 5, mantida na p05; a escala em px é exagerada ~10⁴×). O brilho ∝ v² (energia cinética), não γ − 1
    em escala: o efeito real é ~10⁻⁴ da energia.
    p07: k contínuo em [1, 2] (k < 1 omitido por clareza) -> ΔE ∝ 2/k − 3/4, mapeado na mesma escala dos subníveis da p03.
Uso:
    .venv/bin/python cenas/06_pauli/elipses.py circ_elipse renders/06_pauli/pauli_04_circ_elipse.mp4
    .venv/bin/python cenas/06_pauli/elipses.py circ_elipse previews/pe04 --frames 8,12
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from sommerfeld import kepler_E, elipse
from zeeman_stark import janela, errado
from estrutura_fina import Dubleto, HA, perfil_px, S_D

C2 = COR_NIVEL[2]


def pos_kep(N, a, e, phi, M):
    """Posição na tela (núcleo no foco N, periélio na direção phi) para a anomalia média M (aceita vetor)."""
    E = kepler_E(np.asarray(M, float), e)
    x, y = a * (np.cos(E) - e), a * math.sqrt(1 - e * e) * np.sin(E)
    c, s = math.cos(phi), math.sin(phi)
    return np.stack([N[0] + x * c - y * s, N[1] - (x * s + y * c)], -1)


def eletron_kep(cr, N, a, e, phi, t, T, M0=0.0, al=1.0, s=1.0):
    if al <= 0.01: return None
    M = 2 * math.pi * np.linspace(t - 0.24, t, 18) / T + M0
    pts = pos_kep(N, a, e, phi, M)
    rastro_curvo(cr, pts, al, s); electron(cr, *pts[-1], al, s)
    return pts[-1]


def e_de(k, n=2): return math.sqrt(max(1 - (k / n) ** 2, 0.0))


def troca(t, t0):
    """Elétron sai (fade 0,4 s), 0,2 s vazio, reaparece crescendo (0,6 s). -> (alfa_sai, alfa_entra, escala_entra)."""
    o = 1 - smooth((t - t0) / 0.4); i = smooth((t - t0 - 0.6) / 0.6)
    return o, i, 0.6 + 0.4 * i


class Base:
    """Peças da p03 (lado direito: níveis, setas, janela) e o átomo à esquerda."""
    N, A, PHI, T = (650.0, 480.0), 200.0, 0.0, 4.0
    T0 = 0.0                        # fase orbital herdada da cena anterior (emenda sem salto)

    def __init__(self):
        self.D = Dubleto(); D = self.D
        self.yb, self.Hp = D.YW + D.YB1, D.HP1
        self.hpk = [1.0, D.alt_esq()]

    def esquerda(self, cr, a):
        D = self.D; T = D.DUR
        def f():
            janela(cr, D.XL, D.YW, D.WW, D.HWW, HA, 1.0)
            D.niveis(cr, D.XL, 10.0)
            D.seta(cr, T, D.XL, D.Y3, D.Y2, D.T_AL)
            D.perfil(cr, D.XL, self.yb, D.HP1, -D.WW / 2 + 14, D.WW / 2 - 14, 1.0, 1.0, unico=True)
        fade_group(cr, a, f)

    def direita(self, cr, a_set=(1.0, 1.0), g_set=(0.0, 0.0), g_sub=(0.0, 0.0), g_pk=(0.0, 0.0), frac=(1.0, 1.0)):
        D = self.D
        D.janela_dir(cr, D.DUR)
        D.niveis(cr, D.XR, 10.0, 1.0)
        for i in (0, 1):
            x, y = D.xa[i], D.ysub[i]
            if a_set[i] > 0.01:
                yt = D.Y3 + (y - D.Y3) * frac[i]
                seta_brilho(cr, x, D.Y3 + 6, x, yt - 6, HA, a_set[i], 5.0, 20, 1.0 + 1.5 * g_set[i])
            halo_traco(cr, lambda y=y: (cr.move_to(D.XR - D.HWL, y), cr.line_to(D.XR + D.HWL, y)), HA, 0.8 * g_sub[i], 4.0)
            if g_pk[i] > 0.01: brilho(cr, x, self.yb - self.Hp * self.hpk[i], 44, HA, 0.9 * g_pk[i])

    def orbitas(self, cr, a_c=1.0, a_e=1.0, k_e=1.0, g_c=0.0, g_e=0.0):
        N, A = self.N, self.A
        if a_c > 0.01: elipse(cr, N, A, A, self.PHI, C2, 0.95 * a_c, 4.0, 1.0 + 2.0 * g_c)
        if a_e > 0.01: elipse(cr, N, A, A * k_e / 2, self.PHI, C2, 0.95 * a_e, 4.0, 1.0 + 2.0 * g_e)
        for g, b in ((g_c, A), (g_e, A * k_e / 2)):
            if g > 0.01:
                e = e_de(2 * b / A)
                def bd(b=b, e=e):
                    cr.save(); cr.translate(*N); cr.scale(1, -1); cr.rotate(self.PHI); cr.translate(-A * e, 0)
                    cr.scale(A, b); cr.new_sub_path(); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
                halo_traco(cr, bd, C2, 0.9 * g, 4.0)

    def nucleo(self, cr, a=1.0):
        fade_group(cr, a, lambda: ion(cr, *self.N, 13))

    def eletron(self, cr, t, orb, al=1.0, s=1.0, k_e=1.0):
        """orb = 'c' (círculo) ou 'e' (elipse). Mesmo período nos dois (mesmo a)."""
        e = 0.0 if orb == "c" else e_de(k_e)
        M0 = 0.0 if orb == "c" else math.pi
        return eletron_kep(cr, self.N, self.A, e, self.PHI, t + self.T0, self.T, M0, al, s)


# ------------------------------------------------------------------ p04. círculo -> elipse
class CircElipse(Base):
    DUR = 22.0
    T_SAI, T_NUC, T_CIR, T_EL = 1.0, 2.2, 2.6, 3.6
    T_PC = 4.6                      # pulso círculo <-> subnível de cima
    T_COP, D_COP = 7.0, 1.8         # a cópia se achata
    T_TR1, T_PE = 9.2, 10.6         # elétron -> elipse; pulso elipse <-> subnível de baixo
    T_TR2, T_PC2 = 14.0, 15.4       # elétron -> círculo; pulso de novo

    def draw(self, cr, t):
        self.esquerda(cr, 1 - smooth((t - self.T_SAI) / 1.0))
        pc = max(pulso(t, self.T_PC, 0.15, 1.2), pulso(t, self.T_PC2, 0.15, 1.2)); pe = pulso(t, self.T_PE, 0.15, 1.2)
        self.direita(cr, g_sub=(pc, pe), g_set=(pc, pe), g_pk=(pc, pe))
        kc = smooth((t - self.T_CIR) / 1.0)
        if kc > 0.01:
            orbita_estacionaria(cr, *self.N, self.A, C2, 0.95, 4.0, 1.0 + 2.0 * pc, kc)
        u = smooth((t - self.T_COP) / self.D_COP)
        if u > 0.01:
            k = 2 - u
            self.orbitas(cr, 0.0, smooth(u / 0.25), k, 0.0, pe)
        if pc > 0.01: self.orbitas(cr, 0.0, 0.0, 1.0, pc, 0.0)
        self.nucleo(cr, smooth((t - self.T_NUC) / 0.6))
        # elétron: círculo -> elipse -> círculo
        ke = smooth((t - self.T_EL) / 0.6)
        o1, i1, s1 = troca(t, self.T_TR1); o2, i2, s2 = troca(t, self.T_TR2)
        if t < self.T_TR1 + 0.6: self.eletron(cr, t, "c", ke * o1)
        elif t < self.T_TR2 + 0.6: self.eletron(cr, t, "e", i1 * o2, s1)
        else: self.eletron(cr, t, "c", i2, s2)
        for tt, orb in ((self.T_TR1 + 0.6, "e"), (self.T_TR2 + 0.6, "c")):
            ag = t - tt
            if 0 <= ag < 0.6:
                p = self.posicao(tt + 0.6, orb)
                brilho(cr, *p, 26 + 20 * smooth(ag / 0.6), C2, 0.8 * (1 - smooth(ag / 0.6)))

    def posicao(self, t, orb):
        e = 0.0 if orb == "c" else e_de(1.0); M0 = 0.0 if orb == "c" else math.pi
        return pos_kep(self.N, self.A, e, self.PHI, np.array([2 * math.pi * t / self.T + M0]))[0]


# ------------------------------------------------------------------ p06. duas setas, duas órbitas, dois picos
class DuasLinhas(Base):
    DUR = 18.0
    T0 = 22.0                       # = CircElipse.DUR
    T_DIM = 1.0
    T_A = (2.6, 7.4)               # seta 0 (círculo, subnível de cima) e seta 1 (elipse, de baixo)
    T_TR = 4.8                     # elétron círculo -> elipse
    T_FIM = 10.4

    def draw(self, cr, t):
        dim = 1 - 0.75 * smooth((t - self.T_DIM) / 0.8)
        fr = [smooth((t - ta) / 0.55) for ta in self.T_A]
        chega = [pulso(t, ta + 0.6, 0.12, 1.2) for ta in self.T_A]
        gf = pulso(t, self.T_FIM, 0.15, 1.4)
        g = [max(c, gf) for c in chega]
        self.direita(cr, a_set=(dim, dim), g_sub=g, g_pk=g)
        for i in (0, 1):
            if fr[i] > 0.01:
                D = self.D; x, y = D.xa[i], D.ysub[i]
                yt = D.Y3 + (y - D.Y3) * fr[i]
                seta_brilho(cr, x, D.Y3 + 6, x, yt - 6, HA, 1.0, 5.0, 20, 1.0 + 1.5 * g[i])
                if fr[i] < 1: brilho(cr, x, yt, 30, HA, 1.0)
        self.orbitas(cr, 1.0, 1.0, 1.0, g[0], g[1])
        self.nucleo(cr)
        o, i_, s = troca(t, self.T_TR)
        if t < self.T_TR + 0.6: self.eletron(cr, t, "c", o)
        else: self.eletron(cr, t, "e", i_, s)


# ------------------------------------------------------------------ p07. qual elipse?
class QualElipse(Base):
    DUR = 24.0
    T_DIM, T_G0, T_G1, T_PRE, T_NO, T_SOME, T_RESP = 1.0, 2.2, 6.2, 6.8, 8.6, 11.0, 12.4
    KS = np.linspace(1.0, 1.9, 9)
    T0 = 40.0                       # = CircElipse.DUR + DuasLinhas.DUR

    def __init__(self):
        super().__init__()
        D = self.D
        f = lambda k: 2 / k - 0.75                 # ∝ ΔE relativístico (n = 2)
        self.yk = [D.ysub[0] + (D.ysub[1] - D.ysub[0]) * (f(k) - 0.25) for k in self.KS]
        self.xk = [D.xa[0] + (D.xa[1] - D.xa[0]) * (f(k) - 0.25) for k in self.KS]
        kf = np.linspace(1.0, 2.0, 200)
        self.xf = D.xa[0] + (D.xa[1] - D.xa[0]) * (2 / kf - 1.0)
        self.td = [self.T_G0 + (self.T_G1 - self.T_G0) * i / (len(self.KS) - 1) for i in range(len(self.KS))]

    def previsao(self, cr, a):
        """Perfil previsto com k contínuo: soma das gaussianas (mesma largura da p03), uniforme em k. Tracejado."""
        if a <= 0.01: return
        D = self.D; s = D.s_px
        xs = np.linspace(D.XR - D.WW / 2 + 14, D.XR + D.WW / 2 - 14, 400)
        y = np.exp(-0.5 * ((xs[:, None] - self.xf[None, :]) / s) ** 2).sum(1); y /= y.max()
        pts = [(x, self.yb - self.Hp * v) for x, v in zip(xs, y)]
        cr.save(); rrect(cr, D.XR - D.WW / 2, D.YW - D.HWW / 2, D.WW, D.HWW, 12); cr.clip()
        dashed_line(cr, pts, HA, 0.85 * a, 3.4, (12, 10))
        cr.restore()

    def draw(self, cr, t):
        D = self.D
        dim = 1 - 0.7 * smooth((t - self.T_DIM) / 0.8)
        ks = 1 - smooth((t - self.T_SOME) / 1.2)
        self.direita(cr, a_set=(dim, dim))
        # fantasmas: níveis, setas em leque e elipses
        for k, yk, xk, td in zip(self.KS, self.yk, self.xk, self.td):
            a = smooth((t - td) / 0.5) * ks
            if a <= 0.01: continue
            nivel(cr, D.XR - D.HWL, D.XR + D.HWL, yk, C2, 0.35 * a, 2.0, 0.0)
            seta_brilho(cr, xk, D.Y3 + 6, xk, yk - 6, HA, 0.35 * a, 2.2, 12, 0.0)
            elipse(cr, self.N, self.A, self.A * k / 2, self.PHI, C2, 0.30 * a, 1.6, 0.0)
        self.previsao(cr, smooth((t - self.T_PRE) / 0.8) * ks)
        errado(cr, D.XR + D.WW / 2 + 120, D.YW, smooth((t - self.T_NO) / 0.5) * ks, 1.15,
               1.0 + 1.5 * pulso(t, self.T_NO + 0.4, 0.1, 1.0))
        # a elipse: firme até os fantasmas sumirem; depois "respira" (forma indeterminada)
        r = smooth((t - self.T_RESP) / 1.5)
        k_e = 1.0 + r * 0.45 * math.sin(2 * math.pi * max(t - self.T_RESP, 0) / 4.0)
        self.orbitas(cr, 1.0, 1.0, k_e, 0.0, 0.0)
        self.nucleo(cr)
        self.eletron(cr, t, "e", 1.0, 1.0, k_e)


# ------------------------------------------------------------------ p05. relatividade: lado a lado
class Relatividade:
    """Esquerda: círculo; direita: elipse de mesmo a (periélio à esquerda), mesma escala e mesmo período."""
    DUR = 24.0
    A, T = 230.0, 5.0
    NL, NR = (520.0, 430.0), (1400.0 - 230.0 * e_de(1.0), 430.0)
    YB, HW = 860.0, 150.0
    D_C, D_E = 12.0, 60.0           # quedas dos níveis (razão real 1 : 5; escala exagerada)
    T_ORB, T_EL, T_NIV, T_IG, T_REL, T_DESCE, D_DESCE = 0.0, 1.4, 3.0, 4.6, 8.0, 11.0, 2.4

    def draw(self, cr, t):
        cr.set_source_rgba(*NAVY, 0.15 * smooth(t / 1.0)); cr.rectangle(959, 150, 2, 800); cr.fill()
        ko = smooth((t - self.T_ORB) / 1.2)
        e = e_de(1.0)
        if ko > 0.01:
            orbita_estacionaria(cr, *self.NL, self.A, C2, 0.95, 4.0, 1.0, ko)
            elipse(cr, self.NR, self.A, self.A / 2, math.pi, C2, 0.95 * ko, 4.0, 1.0)
        kn = smooth((t - self.T_ORB) / 0.6)
        for N in (self.NL, self.NR): fade_group(cr, kn, lambda N=N: ion(cr, *N, 13))
        # elétrons; brilho ∝ v² quando a relatividade "liga"
        rel = smooth((t - self.T_REL) / 1.2); ke = smooth((t - self.T_EL) / 0.6)
        vp2 = 2 / (self.A * (1 - e)) - 1 / self.A
        for N, ee, ph, M0 in ((self.NL, 0.0, 0.0, math.pi / 2), (self.NR, e, math.pi, math.pi)):
            p = eletron_kep(cr, N, self.A, ee, ph, t, self.T, M0, ke)
            if p is not None and rel > 0.01:
                r = math.hypot(p[0] - N[0], p[1] - N[1])
                q = (2 / r - 1 / self.A) / vp2                          # (v / v_periélio)²
                brilho(cr, *p, 18 + 62 * q, GOLD, rel * min(1.0, 0.15 + 1.1 * q))
                if q > 0.2: brilho(cr, *p, 30 * q, GOLD, rel * min(1.0, q))
        # níveis: mesma altura (referência de Bohr tracejada) -> descem com a relatividade
        kv = smooth((t - self.T_NIV) / 0.9)
        if kv > 0.01:
            dashed_line(cr, [(self.NL[0] - self.HW - 40, self.YB), (1400 + self.HW + 40, self.YB)], NAVY, 0.45 * kv, 2.0, (10, 9))
        d = smooth((t - self.T_DESCE) / self.D_DESCE)
        ig = pulso(t, self.T_IG, 0.15, 1.2); fim = pulso(t, self.T_DESCE + self.D_DESCE + 0.4, 0.15, 1.4)
        for x, dy in ((self.NL[0], self.D_C), (1400.0, self.D_E)):
            y = self.YB + dy * d
            nivel(cr, x - self.HW, x + self.HW, y, C2, 0.95, 5.0, 1.0 + 2.0 * max(ig, fim), kv)
            if max(ig, fim) > 0.01:
                halo_traco(cr, lambda x=x, y=y: (cr.move_to(x - self.HW, y), cr.line_to(x + self.HW, y)), GOLD, 0.7 * fim, 4.0)


# ------------------------------------------------------------------ p08. Sommerfeld: a elipticidade quantizada
class Quantiza(Base):
    """Abre no último quadro da p07. Guias pontilhadas nas alturas permitidas do semieixo menor (b = a·k/n);
    o semieixo menor da elipse que respira vira um segmento dourado que passa por alturas proibidas; a respiração
    amortece e trava em k = 1. Depois n = 1, 2, 3 lado a lado (a ∝ n, como na bs_21): k = 1..n, escada de semieixos."""
    DUR = 32.0
    T0 = 64.0                                      # = 22 + 18 + 24 (fase orbital continua da p07)
    T_SAI, T_GUIA, T_TRAVA, D_TRAVA = 1.0, 2.4, 8.0, 1.6
    T_PK = (10.2, 11.4)                            # pulsos k = 1 e k = 2 (n = 2)
    T_MV, D_MV = 13.4, 2.0                         # n = 2 vai para o painel do meio
    T_N1, T_N3, T_ACH = 15.6, 16.4, (17.6, 19.6)   # n = 1; n = 3; cópias se achatam (k = 2, depois k = 1)
    T_ESC = 21.4                                   # escada de semieixos (n = 1, 3)
    T_KS = (23.4, 24.8, 26.2)                      # pulsos por k
    AP, YP = 70.0, 540.0                           # a = AP·n nos painéis
    XN = {1: 340.0, 2: 781.0, 3: 1439.0}

    def k_resp(self, t):
        """k da elipse da n = 2: continua a respiração da p07 (t_p07 = t + 24) e amortece até 1."""
        amp = 0.45 * (1 - smooth((t - self.T_TRAVA) / self.D_TRAVA))
        return 1.0 + amp * math.sin(2 * math.pi * (t + 24 - 12.4) / 4.0)

    def geo2(self, t):
        u = smooth((t - self.T_MV) / self.D_MV)
        N = (self.N[0] + (self.XN[2] - self.N[0]) * u, self.N[1] + (self.YP - self.N[1]) * u)
        return N, self.A + (2 * self.AP - self.A) * u

    def semieixo(self, cr, N, a, k, n, al, g=0.0):
        if al <= 0.01: return
        b = a * k / n; cx = N[0] - a * e_de(k, n)
        traco_brilho(cr, lambda: (cr.move_to(cx, N[1]), cr.line_to(cx, N[1] - b)), GOLD, al, 3.5, 1.0 + 2.0 * g)
        cr.arc(cx, N[1] - b, 6.0, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, al); cr.fill()
        if g > 0.01: brilho(cr, cx, N[1] - b, 40, GOLD, 0.9 * g)

    def atomo(self, cr, N, a, n, ks, al, t, T, g=None):
        g = g or {}
        for k, ak in ks:
            if ak > 0.01: elipse(cr, N, a, a * k / n, 0.0, COR_NIVEL[n], 0.95 * al * min(1, ak / 0.25), 4.0, 1.0 + 2.0 * g.get(round(k), 0))
        fade_group(cr, al, lambda: ion(cr, *N, 11))

    def draw(self, cr, t):
        D = self.D
        fade_group(cr, 1 - smooth((t - self.T_SAI) / 1.2), lambda: self.direita(cr, a_set=(0.3, 0.3)))
        N2, a2 = self.geo2(t); k2 = self.k_resp(t)
        gk = {k: pulso(t, tp, 0.15, 1.0) for k, tp in zip((1, 2), self.T_PK)}
        for i, tp in enumerate(self.T_KS):
            gk[i + 1] = max(gk.get(i + 1, 0), pulso(t, tp, 0.15, 1.1))
        # guias das alturas permitidas (n = 2)
        kg = smooth((t - self.T_GUIA) / 0.8) * (1 - smooth((t - self.T_MV + 0.6) / 0.6))
        if kg > 0.01:
            for k in (1, 2):
                y = N2[1] - a2 * k / 2
                dashed_line(cr, [(N2[0] - a2 - 220, y), (N2[0] + a2 + 60, y)], NAVY, 0.6 * kg, 2.4, (3, 8))
        # n = 2: círculo + elipse (respira, trava em k = 1)
        self.atomo(cr, N2, a2, 2, [(2, 1.0), (k2, 1.0)], 1.0, t, 0, {2: gk[2], 1: gk[1] if t > self.T_TRAVA else 0})
        ks = smooth((t - self.T_GUIA) / 0.8)
        self.semieixo(cr, N2, a2, k2, 2, ks, gk[1] if t > self.T_TRAVA + self.D_TRAVA else 0.0)
        self.semieixo(cr, N2, a2, 2, 2, ks, gk[2])
        tr = pulso(t, self.T_TRAVA + self.D_TRAVA, 0.15, 1.0)
        if tr > 0.01: brilho(cr, N2[0] - a2 * e_de(1.0), N2[1] - a2 / 2, 50, GOLD, tr)
        eletron_kep(cr, N2, a2, e_de(k2), 0.0, t + self.T0, self.T, math.pi, 1.0)
        # n = 1 e n = 3
        a1, a3 = self.AP, 3 * self.AP
        N1, N3 = (self.XN[1], self.YP), (self.XN[3], self.YP)
        k1 = smooth((t - self.T_N1) / 1.0)
        if k1 > 0.01:
            orbita_estacionaria(cr, *N1, a1, COR_NIVEL[1], 0.95, 4.0, 1.0 + 2.0 * gk.get(1, 0), k1)
            fade_group(cr, k1, lambda: ion(cr, *N1, 11))
            eletron_kep(cr, N1, a1, 0.0, 0.0, t, 4.0 * 0.5 ** 1.5, 0.0, smooth((t - self.T_N1 - 0.8) / 0.5))
        k3 = smooth((t - self.T_N3) / 1.0)
        if k3 > 0.01:
            orbita_estacionaria(cr, *N3, a3, COR_NIVEL[3], 0.95, 4.0, 1.0 + 2.0 * gk.get(3, 0), k3)
            fade_group(cr, k3, lambda: ion(cr, *N3, 11))
            ach = [smooth((t - ta) / 1.6) for ta in self.T_ACH]
            for kk, u in zip((2, 1), ach):
                if u > 0.01: elipse(cr, N3, a3, a3 * (3 - u * (3 - kk)) / 3, 0.0, COR_NIVEL[3], 0.95 * min(1, u / 0.25), 4.0, 1.0 + 2.0 * gk.get(kk, 0))
            T3 = 4.0 * 1.5 ** 1.5
            if ach[1] > 0.99: eletron_kep(cr, N3, a3, e_de(1, 3), 0.0, t, T3, math.pi, smooth((t - self.T_ACH[1] - 1.6) / 0.5))
            else: eletron_kep(cr, N3, a3, 0.0, 0.0, t, T3, 0.0, smooth((t - self.T_N3 - 0.8) / 0.5) * (1 - smooth((t - self.T_ACH[1]) / 0.4)))
        ke = smooth((t - self.T_ESC) / 0.8)
        self.semieixo(cr, N1, a1, 1, 1, ke, gk.get(1, 0) if t > self.T_ESC else 0)
        for kk in (1, 2, 3): self.semieixo(cr, N3, a3, kk, 3, ke, gk.get(kk, 0) if t > self.T_ESC else 0)


# ------------------------------------------------------------------ p08 com rótulos (pedido do Eudão): estilo.tipo, cinza
def eq_igual(*partes, tam=44):
    """Seq com " = " entre as partes (o tipógrafo descarta espaços)."""
    itens = []
    for i, p in enumerate(partes):
        if i: itens += [Esp(0.25), T("=", it=False), Esp(0.25)]
        itens.append(T(p) if isinstance(p, str) else p)
    return Equacao(Seq(*itens), tam)


class QuantizaRotulos(Quantiza):
    """A p08 com rótulos, mesmos tempos, na notação moderna (ℓ = k − 1; pedido do Eudão: sem a regra b/a nem a e b):
    ℓ = 0/ℓ = 1 nas guias, n = 1, 2, 3 sob os átomos e ℓ = 0..n − 1 ao lado da escada de semieixos."""
    def __init__(self):
        super().__init__()
        # notação moderna (pedido do Eudão): ℓ = k − 1
        self.ks = {k: eq_igual("ℓ", str(k - 1), tam=40) for k in (1, 2, 3)}
        self.ns = {n: eq_igual("n", str(n), tam=48) for n in (1, 2, 3)}

    def draw(self, cr, t):
        super().draw(cr, t)
        N2, a2 = self.geo2(t)
        f1 = 1 - smooth((t - self.T_MV + 0.6) / 0.6)                  # rótulos da 1ª fase saem
        # ℓ = 0 e ℓ = 1 nas guias
        kg = smooth((t - self.T_GUIA - 0.3) / 0.8) * f1
        for k in (1, 2):
            self.ks[k].draw(cr, N2[0] + a2 + 75, N2[1] - a2 * k / 2, "l", kg)
        # n sob cada átomo
        yN = 830.0
        an = {2: smooth((t - self.T_MV - self.D_MV) / 0.7), 1: smooth((t - self.T_N1 - 0.4) / 0.7),
              3: smooth((t - self.T_N3 - 0.4) / 0.7)}
        for n, x in self.XN.items():
            self.ns[n].draw(cr, x, yN + 10 * (1 - an[n]), "c", an[n])
        # ℓ ao lado da escada de semieixos (pontilhado do ponto dourado até o rótulo)
        ke2 = smooth((t - self.T_ESC - 0.4) / 0.8)
        if ke2 > 0.01:
            for n in (1, 2, 3):
                a = self.AP * n; N = (self.XN[n], self.YP)
                for k in range(1, n + 1):
                    xd, yd = N[0] - a * e_de(k, n), N[1] - a * k / n
                    xl = N[0] + a + 26
                    dashed_line(cr, [(xd + 9, yd), (xl - 8, yd)], NAVY, 0.35 * ke2, 1.6, (3, 7))
                    self.ks[k].draw(cr, xl, yd, "l", ke2, glow=1.5 * pulso(t, self.T_KS[k - 1], 0.15, 1.1))


MODOS = {"circ_elipse": CircElipse, "relatividade": Relatividade, "duas_linhas": DuasLinhas, "qual_elipse": QualElipse, "quantiza_k": Quantiza,
         "quantiza_k_rotulos": QuantizaRotulos}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
