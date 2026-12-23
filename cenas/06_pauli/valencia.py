"""Vídeo 09 (Pauli): fechamento de camadas (Bohr) e elétrons de valência. Símbolos dos elementos na tabela em
estilo.tipo (cinza). Fundo branco, quadro inteiro. 41,2 s (duração da narração).

Layout: átomo de Bohr plano à esquerda (anéis nas cores COR_NIVEL[n], elétrons sobre eles) e tabela periódica
esquemática à direita (18 colunas, 7 linhas; linhas 4–7 esmaecidas, só referência de forma).
Fases:
    A (0–17)   Cada elemento soma um elétron: H, He (n = 1 fecha), Li…Ne (passo de 1 s; n = 2 fecha), Na…Ar (rápido).
               A célula acende junto com a chegada do elétron; anel novo nasce no Li e no Na.
    B (17–27)  Camadas completas: o átomo troca He -> Ne -> Ar (crossfade), camada externa pulsa;
               coluna 18 acende (halo dourado) e desce até o Rn.
    C (27–33)  Valência: Ar -> Na; caroço (núcleo + camadas internas) esmaece; o elétron externo ganha brilho.
    D (33–41)  Mesma coluna: Na encolhe e sobe; Li acima, K abaixo, mesma valência (1 elétron com brilho);
               pontilhados até as células; coluna 1 acende. Quadro parado no fim.

Física / ressalvas: camadas no esquema 2-8-8 (Ar = 2-8-8, K = 2-8-8-1), que é o preenchimento real até o K; posições
dos elétrons nos anéis ilustrativas (lugares fixos, giro lento); raios ∝ n, não n². O He fica na coluna 18 com 2
elétrons externos (camada cheia), sem conflito com a cena porque a cena só agrupa por coluna os metais alcalinos.
Uso:
    .venv/bin/python cenas/06_pauli/valencia.py renders/06_pauli/pauli_24_valencia.mp4
    .venv/bin/python cenas/06_pauli/valencia.py previews/pv24 --frames 9,22,30,39
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "04_bohr"))
from estilo import *
from bohr import pulso, fade_group

TABELA = [
    "H . . . . . . . . . . . . . . . . He",
    "Li Be . . . . . . . . . . B C N O F Ne",
    "Na Mg . . . . . . . . . . Al Si P S Cl Ar",
    "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr",
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe",
    "Cs Ba La Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn",
    "Fr Ra Ac Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og",
]
ORDEM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar".split()     # Z = 1..18
CONF = {"He": (2,), "Ne": (2, 8), "Ar": (2, 8, 8), "Li": (2, 1), "Na": (2, 8, 1), "K": (2, 8, 8, 1)}


def conf_z(z):
    """Camadas até Z = 18 (2, 8, 8)."""
    out, cap = [], (2, 8, 8)
    for c in cap:
        if z <= 0: break
        out.append(min(z, c)); z -= c
    return tuple(out)


def angulo_lugar(n, j):
    """Lugar fixo j do anel n (graus): n = 1 em cima/embaixo; n ≥ 2: cima, baixo, dir., esq., depois diagonais."""
    if n == 1: return (90, 270)[j]
    return 90 - 45 * (0, 4, 2, 6, 1, 5, 3, 7)[j]


class Valencia:
    DUR = 41.2
    CX, CY, S = 380.0, 540.0, 1.25                      # átomo principal
    RB = {1: 75.0, 2: 145.0, 3: 215.0, 4: 285.0}       # raio base dos anéis (× escala)
    WROT = {1: 14.0, 2: 9.0, 3: 6.5, 4: 5.0}           # giro lento (graus/s)
    X0, Y0, CEL, GAP = 700.0, 312.0, 60.0, 6.0          # tabela
    # fase A
    T_Z = [1.6, 2.4] + [3.6 + 1.0 * i for i in range(8)] + [12.0 + 0.55 * i for i in range(8)]
    # fase B
    T_NOB = {"He": 17.6, "Ne": 20.3, "Ar": 23.0}; D_X = 0.6
    T_COL18 = 24.2
    # fase C / D
    T_NA, T_CARO, T_VAL = 27.0, 28.4, 29.0
    T_D, D_D = 33.0, 1.4
    POS_D = {"Li": (380.0, 200.0), "Na": (380.0, 453.0), "K": (380.0, 793.0)}; SD = 0.62
    T_GUIA, T_COL1 = 35.0, 35.6

    def __init__(self):
        self.cel = {}
        for r, linha in enumerate(TABELA):
            for c, s in enumerate(linha.split()):
                if s != ".": self.cel[s] = (r + 1, c + 1)
        self.sym = {s: Equacao(T(s, it=False), 27) for s in self.cel}

    # ------------------------------------------------------------ tabela
    def xy_cel(self, s):
        r, c = self.cel[s]
        P = self.CEL + self.GAP
        return self.X0 + (c - 1) * P + self.CEL / 2, self.Y0 + (r - 1) * P + self.CEL / 2

    def tabela(self, cr, t):
        a0 = smooth(t / 1.0)
        if a0 <= 0.01: return
        h = self.CEL / 2
        # aceso de cada célula (fase A): tom do período, some no início da fase C
        lit_a = 1 - smooth((t - self.T_NA) / 1.0)
        ativo = {}
        for i, s in enumerate(ORDEM):
            k = smooth((t - self.T_Z[i] + 0.15) / 0.35)
            if k > 0.01: ativo[s] = k * lit_a
        # halos dourados: coluna 18 (fase B) e coluna 1 (fase D)
        ouro = {}
        fim_b = 1 - smooth((t - self.T_NA) / 1.0)
        for s, t0 in self.T_NOB.items(): ouro[s] = smooth((t - t0 - 0.3) / 0.5) * fim_b
        for i, s in enumerate(("Kr", "Xe", "Rn", "Og")):
            ouro[s] = smooth((t - self.T_COL18 - 0.25 * i) / 0.5) * fim_b
        for i, s in enumerate(("H", "Li", "Na", "K", "Rb", "Cs", "Fr")):
            ouro[s] = max(ouro.get(s, 0), smooth((t - self.T_COL1 - 0.2 * i) / 0.5))
        for s, (r, c) in self.cel.items():
            x, y = self.xy_cel(s)
            go = ouro.get(s, 0.0)
            base = max(1.0 if r <= 3 else 0.42, go) * a0
            b = lambda x=x, y=y: rrect(cr, x - h, y - h, self.CEL, self.CEL, 9)
            b(); cr.set_source_rgba(*BOX_TINT, base); cr.fill()
            k = ativo.get(s, 0.0)
            if k > 0:
                b(); cr.set_source_rgba(*COR_NIVEL[r], 0.16 * k); cr.fill()
            if go > 0.01:
                b(); cr.set_source_rgba(*GOLD, 0.12 * go); cr.fill()
            b(); cr.set_source_rgba(*NAVY, base * 0.22 + 0.4 * k); cr.set_line_width(1.6); cr.stroke()
            if go > 0.01:
                halo_traco(cr, b, GOLD, go, 3.0)
                b(); cr.set_source_rgba(*GOLD, go); cr.set_line_width(2.6); cr.stroke()
            # pulso da célula na chegada do elétron (fase A) e na troca para o Na (fase C)
            if s == "Na":                                # célula do Na em destaque nas fases C e D
                kn = smooth((t - self.T_NA - 0.3) / 0.6)
                if kn > 0.01:
                    b(); cr.set_source_rgba(*COR_NIVEL[3], 0.18 * kn * (1 - go)); cr.fill()
                    b(); cr.set_source_rgba(*COR_NIVEL[3], 0.9 * kn * (1 - go)); cr.set_line_width(2.6); cr.stroke()
            if s in ORDEM:
                tz = self.T_Z[ORDEM.index(s)]
                g = pulso(t, tz, 0.15, 0.9)
                if s == "Na": g = max(g, pulso(t, self.T_NA + 0.5, 0.2, 1.2))
                if g > 0.01: halo_traco(cr, b, COR_NIVEL[r], g, 3.5)
            al = base * (0.78 + 0.22 * max(k, go))
            self.sym[s].draw(cr, x, y, a=al)

    # ------------------------------------------------------------ átomo
    def anel_xy(self, cx, cy, s, n, j, t):
        a = math.radians(angulo_lugar(n, j) + self.WROT[n] * t)
        R = self.RB[n] * s
        return cx + R * math.cos(a), cy - R * math.sin(a)

    def atomo(self, cr, t, cx, cy, s, occ, anel, caro=1.0, val=0.0, g_ext=0.0, novo=None):
        """occ: {n: [alfa de cada lugar]}; anel: {n: (alfa, frac)}; caro: opacidade do núcleo + camadas internas;
        val: brilho dourado nos elétrons da camada externa; g_ext: pulso de halo no anel externo;
        novo: {(n, j): idade} para o elétron que acabou de chegar (cresce + flash)."""
        ext = max([n for n, (a_, f_) in anel.items() if a_ > 0.5] or [1])
        es = 0.75 if s < 1 else 1.0
        for n in sorted(anel):
            a_, f_ = anel[n]
            if a_ <= 0.01: continue
            ka = a_ * (caro if n < ext else 1.0)
            R = self.RB[n] * s
            orbita_estacionaria(cr, cx, cy, R, COR_NIVEL[n], ka, 3.5 * es, 0.6, f_)
            if n == ext and g_ext > 0.01:
                halo_traco(cr, lambda: cr.arc(cx, cy, R, 0, 2 * math.pi), COR_NIVEL[n], g_ext, 4.0)
        ion(cr, cx, cy, R_ION * (0.8 if s < 1 else 1.0)) if caro >= 0.999 else \
            fade_group(cr, caro, lambda: ion(cr, cx, cy, R_ION * (0.8 if s < 1 else 1.0)))
        for n, al in occ.items():
            for j, a_ in enumerate(al):
                if a_ <= 0.01: continue
                x, y = self.anel_xy(cx, cy, s, n, j, t)
                interno = n < ext
                ka = a_ * (caro if interno else 1.0)
                sc = es
                if novo and (n, j) in novo:
                    age = novo[(n, j)]
                    sc *= 1 + 0.6 * (1 - smooth(age / 0.4))
                    flash(cr, x, y, age, COR_NIVEL[n], 30)
                if not interno and val > 0.01: brilho(cr, x, y, 46 * es, GOLD, min(val, 1.2))
                electron(cr, x, y, ka, sc)

    @staticmethod
    def occ_de(conf):
        return {n + 1: [1.0] * c + [0.0] * ((2 if n == 0 else 8) - c) for n, c in enumerate(conf)}

    def mistura(self, ca, cb, k):
        """Crossfade entre configurações (lugares comuns ficam firmes)."""
        oa, ob = self.occ_de(ca), self.occ_de(cb)
        occ, anel = {}, {}
        for n in set(oa) | set(ob):
            la = oa.get(n, [0.0] * (2 if n == 1 else 8)); lb = ob.get(n, [0.0] * (2 if n == 1 else 8))
            occ[n] = [x + (y - x) * k for x, y in zip(la, lb)]
            anel[n] = ((n in oa) + ((n in ob) - (n in oa)) * k, 1.0)
        return occ, anel

    def draw(self, cr, t):
        self.tabela(cr, t)
        if t < self.T_NOB["He"]: self.fase_a(cr, t)
        elif t < self.T_NA: self.fase_b(cr, t)
        else: self.fase_cd(cr, t)

    def fase_a(self, cr, t):
        a0 = smooth(t / 1.0)
        z = sum(1 for tz in self.T_Z if t >= tz - 0.15)
        conf = conf_z(z)
        occ = {1: [0.0, 0.0], 2: [0.0] * 8, 3: [0.0] * 8}
        novo = {}
        zz = 0
        for n, c in enumerate(conf, 1):
            for j in range(c):
                tz = self.T_Z[zz]; zz += 1
                occ[n][j] = smooth((t - tz + 0.15) / 0.3)
                if t - tz < 0.6: novo[(n, j)] = max(t - tz, 0.0)
        anel = {1: (a0, 1.0)}
        for n, zi in ((2, 2), (3, 10)):                  # anel nasce 0,7 s antes do 1º elétron
            kf = smooth((t - self.T_Z[zi] + 0.8) / 0.6)
            anel[n] = (1.0 if kf > 0 else 0.0, kf)
        g = max(pulso(t, self.T_Z[1] + 0.3, 0.2, 1.0), pulso(t, self.T_Z[9] + 0.3, 0.2, 1.2),
                pulso(t, self.T_Z[17] + 0.3, 0.2, 1.2))
        self.atomo(cr, t, self.CX, self.CY, self.S, occ, anel, caro=a0, g_ext=g, novo=novo)

    def fase_b(self, cr, t):
        tN = self.T_NOB
        if t < tN["Ne"]: ca, cb, t0 = CONF["Ar"], CONF["He"], tN["He"]
        elif t < tN["Ar"]: ca, cb, t0 = CONF["He"], CONF["Ne"], tN["Ne"]
        else: ca, cb, t0 = CONF["Ne"], CONF["Ar"], tN["Ar"]
        occ, anel = self.mistura(ca, cb, smooth((t - t0) / self.D_X))
        g = 0.55 * smooth((t - t0 - 0.5) / 0.6) + 0.6 * pulso(t, t0 + 0.9, 0.25, 1.3)
        g *= 1 - smooth((t - self.T_NA + 0.8) / 0.8) if cb == CONF["Ar"] else 1.0
        self.atomo(cr, t, self.CX, self.CY, self.S, occ, anel, g_ext=g)

    def fase_cd(self, cr, t):
        occ, anel = self.mistura(CONF["Ar"], CONF["Na"], smooth((t - self.T_NA) / self.D_X))
        caro = 1 - 0.62 * smooth((t - self.T_CARO) / 1.0)
        val = 0.85 * smooth((t - self.T_VAL) / 0.8) + 0.5 * pulso(t, self.T_VAL + 1.0, 0.2, 1.0) \
            + 0.5 * pulso(t, 37.4, 0.25, 1.2)
        kd = smooth((t - self.T_D) / self.D_D)
        xn, yn = self.POS_D["Na"]
        cx = self.CX + (xn - self.CX) * kd; cy = self.CY + (yn - self.CY) * kd
        s = self.S + (self.SD - self.S) * kd
        self.atomo(cr, t, cx, cy, s, occ, anel, caro=caro, val=val)
        ko = smooth((t - self.T_D - 0.8) / 1.0)
        if ko > 0.01:
            for el in ("Li", "K"):
                x, y = self.POS_D[el]
                fade_group(cr, ko, lambda el=el, x=x, y=y: self.atomo(
                    cr, t, x, y, self.SD, *self.mistura(CONF[el], CONF[el], 1.0), caro=caro, val=val))
        kg = smooth((t - self.T_GUIA) / 1.0)
        if kg > 0.01:
            for i, el in enumerate(("Li", "Na", "K")):
                k = smooth((t - self.T_GUIA - 0.2 * i) / 1.0)
                if k <= 0.01: continue
                x, y = self.POS_D[el]; n = len(CONF[el])
                xa, ya = x + self.RB[n] * self.SD + 26, y
                xc, yc = self.xy_cel(el); xb, yb = xc - self.CEL / 2 - 10, yc
                dashed_line(cr, [(xa, ya), (xa + (xb - xa) * k, ya + (yb - ya) * k)], GOLD, 0.75, 2.0, (3, 7))
                cr.set_dash([])


if __name__ == "__main__":
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Valencia(), out, stills)
