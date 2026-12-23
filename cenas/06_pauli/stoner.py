"""Vídeo 09 (Pauli): Stoner (1924), até 2n² elétrons por camada n -> camadas completas com 2, 8, 18. Rótulos em estilo.tipo (N = 2n², n = …, N = …).
Fundo branco. Só os 2/3 à direita do quadro (x > 640): o 1/3 à esquerda fica para a foto do Stoner.

Modo:
    stoner (26 s) Átomo 3D com três cascas (n = 1, 2, 3; câmera elevada girando, como na p20/p21), cada casca
           ligada por pontilhado a um nível à direita. Sobre cada nível surgem os estados disponíveis: um
           quadrado n×n de células (n²), cada célula com um lugar vazio que se desdobra em dois (×2) -> 2, 8, 18.
           Depois os elétrons enchem os lugares (no nível e, ao mesmo tempo, na casca); casca cheia -> pulso.

Física: a contagem 2n² é a de Stoner (ele somou subgrupos; o "2 por célula" é a leitura posterior de Pauli,
aqui só como agrupamento visual). As posições dos elétrons na casca são ilustrativas (pontos bem espalhados
numa esfera), não posições físicas. Raios das cascas ∝ n (não n²) e espaçamento dos níveis qualitativo.
Uso:
    .venv/bin/python cenas/06_pauli/stoner.py stoner renders/06_pauli/pauli_22_stoner.mp4
    .venv/bin/python cenas/06_pauli/stoner.py stoner previews/ps22 --frames 6,11,17,23
    .venv/bin/python cenas/06_pauli/stoner.py subniveis renders/06_pauli/pauli_23_subniveis.mp4   (p23, 41,1 s; ver a classe)
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group


def esfera(N, seed):
    """N pontos bem espalhados numa esfera unitária (relaxação de Thomson)."""
    rng = np.random.default_rng(seed)
    P = rng.normal(size=(N, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    for _ in range(600):
        d = P[:, None, :] - P[None, :, :]; r = np.linalg.norm(d, axis=2) + np.eye(N)
        F = (d / r[:, :, None] ** 3).sum(axis=1)
        P += 0.02 * F; P /= np.linalg.norm(P, axis=1)[:, None]
    return P


class Stoner:
    DUR = 26.0
    CX, CY = 980.0, 545.0
    RN = {1: 95.0, 2: 190.0, 3: 285.0}
    PHI = math.radians(22); W_ROT = math.radians(14)
    XN0, XN1 = 1380.0, 1680.0
    YN = {1: 865.0, 2: 615.0, 3: 335.0}
    XR, DYN = 1712.0, 52.0                                     # coluna dos rótulos n = … (no nível) e N = … (acima)
    T_EQ, EQ_POS = 13.0, (1620.0, 92.0)                        # N = 2n² em destaque
    ANG = {1: -40.0, 2: -4.0, 3: 38.0}                        # ponto da casca de onde sai o pontilhado
    CW, CH, GAP = 72.0, 50.0, 8.0                              # célula do quadrado n×n
    DX = 16.0                                                  # meia distância entre os dois lugares da célula
    # fases
    T_CASCA = {1: 0.6, 2: 1.3, 3: 2.0}; D_CASCA = 1.2
    T_NIV = 3.2
    T_CEL = {1: 4.8, 2: 6.4, 3: 8.8}; ST_CEL = {1: 0.0, 2: 0.3, 3: 0.18}
    T_DUP = {1: 5.6, 2: 7.9, 3: 10.7}; D_DUP = 0.6
    T_ENCHE = {1: 12.6, 2: 14.3, 3: 17.4}; ST_ENCHE = {1: 0.5, 2: 0.3, 3: 0.2}

    def __init__(self):
        self.pos = {n: esfera(2 * n * n, 10 + n) for n in (1, 2, 3)}
        self.te = {}                                            # instante de chegada de cada elétron
        self.tfecha = {}
        for n in (1, 2, 3):
            ts = [self.T_ENCHE[n] + self.ST_ENCHE[n] * i for i in range(2 * n * n)]
            self.te[n] = ts; self.tfecha[n] = ts[-1] + 0.5
        ig = lambda s: (Esp(0.25), T(s, it=False), Esp(0.25))
        self.eq = Equacao(Seq(T("N"), *ig("="), T("2"), Idx(T("n"), sup=T("2"))), 64)
        self.lab_n = {n: Equacao(Seq(T("n"), *ig("="), T(str(n))), 42) for n in (1, 2, 3)}
        self.lab_N = {n: Equacao(Seq(T("N"), *ig("="), T(str(2 * n * n))), 42) for n in (1, 2, 3)}

    # ------------------------------------------------------------ geometria
    def tela(self, P, t):
        psi = self.W_ROT * t; phi = self.PHI
        c, s = math.cos(psi), math.sin(psi)
        x = P[:, 0] * c + P[:, 2] * s; z = -P[:, 0] * s + P[:, 2] * c; y = P[:, 1]
        return self.CX + x, self.CY - (y * math.cos(phi) - z * math.sin(phi)), y * math.sin(phi) + z * math.cos(phi)

    def celula(self, n, i):
        """Centro da célula i (linha a linha, de cima para baixo) do quadrado n×n sobre o nível n."""
        r, c = divmod(i, n)
        w = n * self.CW + (n - 1) * self.GAP
        x = (self.XN0 + self.XN1) / 2 - w / 2 + self.CW / 2 + c * (self.CW + self.GAP)
        ybase = self.YN[n] - 18
        y = ybase - self.CH / 2 - (n - 1 - r) * (self.CH + self.GAP)
        return x, y

    # ------------------------------------------------------------ desenho
    def draw(self, cr, t):
        g = {n: pulso(t, self.tfecha[n], 0.2, 1.4) for n in (1, 2, 3)}
        self.guias(cr, t)
        self.atomo(cr, t, g)
        self.niveis(cr, t, g)
        self.rotulos(cr, t, g)

    def rotulos(self, cr, t, g):
        """N = 2n² em destaque (sobe 10 px com fade, brilho curto); n = … com o nível; N = … quando a casca fecha."""
        k = smooth((t - self.T_EQ) / 0.6)
        if k > 0.01:
            x, y = self.EQ_POS
            self.eq.draw(cr, x, y + 10 * (1 - k), a=k, glow=pulso(t, self.T_EQ + 0.6, 0.2, 1.2))
        for n in (1, 2, 3):
            kn = smooth((t - self.T_NIV - 0.3 * (n - 1) - 0.8) / 0.6)
            if kn > 0.01: self.lab_n[n].draw(cr, self.XR, self.YN[n] + 8 * (1 - kn), ha="l", a=kn)
            kN = smooth((t - self.tfecha[n] + 0.2) / 0.6)
            if kN > 0.01:
                self.lab_N[n].draw(cr, self.XR, self.YN[n] - self.DYN + 10 * (1 - kN), ha="l", a=kN, glow=g[n])

    def guias(self, cr, t):
        for n in (1, 2, 3):
            k = smooth((t - self.T_NIV - 0.3 * (n - 1)) / 1.2)
            if k <= 0.01: continue
            a = math.radians(self.ANG[n]); R = self.RN[n]
            xa, ya = self.CX + R * math.cos(a), self.CY - R * math.sin(a)
            xb, yb = self.XN0 - 14, self.YN[n]
            dashed_line(cr, [(xa, ya), (xa + (xb - xa) * k, ya + (yb - ya) * k)], COR_NIVEL[n], 0.55, 1.6, (3, 7))
            cr.set_dash([])

    def atomo(self, cr, t, g):
        a0 = smooth(t / 0.8)
        def corpo():
            for n in (3, 2, 1):
                kc = smooth((t - self.T_CASCA[n]) / self.D_CASCA)
                if kc <= 0.01: continue
                R, col, amax = self.RN[n], COR_NIVEL[n], (0.13, 0.16, 0.20)[n - 1]
                gr = cairo.RadialGradient(self.CX, self.CY, 0, self.CX, self.CY, R)
                gr.add_color_stop_rgba(0.0, *col, 0.0); gr.add_color_stop_rgba(0.72, *col, 0.25 * amax * kc)
                gr.add_color_stop_rgba(0.96, *col, 0.75 * amax * kc * (1 + 0.8 * g[n])); gr.add_color_stop_rgba(1.0, *col, 0.0)
                cr.set_source(gr); cr.arc(self.CX, self.CY, R, 0, 2 * math.pi); cr.fill()
                gp = pulso(t, self.T_CASCA[n] + self.D_CASCA, 0.2, 0.9)
                traco_brilho(cr, lambda R=R: cr.arc(self.CX, self.CY, R - 2, 0, 2 * math.pi), col,
                             (0.30 + 0.45 * g[n]) * kc, 1.6 + 1.4 * g[n], 0.6 + 2.2 * (g[n] + gp))
            els = []
            for n in (1, 2, 3):
                X, Y, D = self.tela(self.RN[n] * self.pos[n], t)
                for i, te in enumerate(self.te[n]):
                    k = smooth((t - te) / 0.4)
                    if k > 0.01: els.append((D[i], X[i], Y[i], k, t - te, n))
            els.sort()
            for d, x, y, k, age, n in els:
                if d < 0: self.eletron(cr, x, y, k, age, n, 0.75)
            ion(cr, self.CX, self.CY, R_ION)
            for d, x, y, k, age, n in els:
                if d >= 0: self.eletron(cr, x, y, k, age, n, 1.0)
        fade_group(cr, a0, corpo)

    def eletron(self, cr, x, y, k, age, n, a):
        brilho(cr, x, y, 34, COR_NIVEL[n], 0.55 * pulso(age, 0.15, 0.15, 0.6))
        electron(cr, x, y, a * k, 0.6 + 0.4 * k)

    def niveis(self, cr, t, g):
        for n in (1, 2, 3):
            kk = smooth((t - self.T_NIV - 0.3 * (n - 1)) / 1.2)
            if kk <= 0.01: continue
            col = COR_NIVEL[n]
            nivel(cr, self.XN0, self.XN1, self.YN[n], col, 0.95, 5.0, 1.0 + 2.0 * g[n], frac=kk)
            kdup = smooth((t - self.T_DUP[n]) / self.D_DUP)
            for i in range(n * n):
                kc = smooth((t - self.T_CEL[n] - self.ST_CEL[n] * i) / 0.5)
                if kc <= 0.01: continue
                x, y = self.celula(n, i)
                s = 0.7 + 0.3 * kc; w, h = self.CW * s, self.CH * s
                rrect(cr, x - w / 2, y - h / 2, w, h, 10 * s)
                cr.set_source_rgba(*col, (0.08 + 0.10 * g[n]) * kc); cr.fill_preserve()
                cr.set_source_rgba(*col, (0.35 + 0.4 * g[n]) * kc); cr.set_line_width(1.6 + 1.2 * g[n]); cr.stroke()
                if g[n] > 0.01:
                    halo_traco(cr, lambda: rrect(cr, x - w / 2, y - h / 2, w, h, 10 * s), col, g[n], 3.0)
                for j, sg in enumerate((-1, 1)):
                    xs = x + sg * self.DX * kdup
                    te = self.te[n][2 * i + j]; ke = smooth((t - te) / 0.4)
                    # lugar vazio (some quando o elétron chega)
                    av = 0.55 * kc * (1 - ke)
                    if av > 0.01:
                        cr.new_sub_path(); cr.arc(xs, y, R_E * 0.85, 0, 2 * math.pi)
                        cr.set_source_rgba(*NAVY, av); cr.set_line_width(1.8); cr.stroke()
                    if ke > 0.01: self.eletron(cr, xs, y, ke, t - te, n, 1.0)


class Subniveis(Stoner):
    """p23 (41,1 s), emenda no último quadro da p22 (câmera em T22 + t). Rótulos em estilo.tipo. Quadro inteiro:
    em 1,4 s o átomo e o diagrama saem do layout de 2/3 da p22 (átomo para x = 560, ×1,2; diagrama 280 px à esquerda).
    A (0–7,2): gases nobres: só n = 1 (He), n = 1 + 2 (Ne), e Ar = 2-8-8 (n = 3 com 3s e 3p cheios, os 10 lugares
       do 3d vazios: 18 elétrons no total, mas a camada n = 3 não está cheia); depois o n = 3 se completa.
    B (7,2–18,5): cada quadrado n×n se decompõe em "L"s de 1, 3, 5 células (ℓ = 0, 1, 2; halo dourado um a um);
       o nível n se abre em subníveis, cada um com sua fileira de 2ℓ + 1 células (m_ℓ) × 2; rótulos 1s … 3d.
    C (18,5–28,5): foco no n = 3 (os outros esmaecem): ℓ = 0, 1, 2 ao lado de 3s, 3p, 3d.
    D (28,5–41,1): o diagrama sai, o átomo vai ao centro do quadro e cresce; órbitas fixas (anéis) aparecem e se
       dissolvem; as cascas viram regiões espessas e os elétrons passam a vagar dentro delas (3D)."""
    DUR = 41.1
    T22 = 26.0
    D_LAY, X_AT, S_AT, DXD = 1.4, 560.0, 1.2, -280.0           # saída do layout de 2/3
    T_HE, T_NE, T_AR, T_CHEIO = 1.0, 3.0, 4.8, 6.3
    T_SAI = 6.2
    T_GNOM = {0: 7.2, 1: 7.7, 2: 8.2}                          # subdivisão começa em 7,2 s (pedido do Eudão)
    T_REL = {1: 8.0, 2: 8.3, 3: 8.6}; D_REL = 2.2
    T_LAB = 11.0
    T_FOCO = 18.5; T_ELL = {0: 20.0, 1: 21.8, 2: 23.6}
    T_LIMPA = 28.5; T_MOVE, D_MOVE = 29.5, 3.0; XF, SF = 960.0, 1.4
    T_ORB = 31.5; T_REG, D_REG = 33.5, 2.0
    XS0, XS1 = 1420.0, 1858.0                                  # coordenadas antes do deslocamento DXD
    YS = {(1, 0): 930.0, (2, 0): 790.0, (2, 1): 680.0, (3, 0): 535.0, (3, 1): 425.0, (3, 2): 315.0}
    CW2, CH2, GAP2, DX2 = 72.0, 50.0, 8.0, 16.0
    LETRA = "spd"

    def __init__(self):
        super().__init__()
        self.lm = {}
        for n in (1, 2, 3):
            chaves = {}
            for i in range(n * n):
                r, c = divmod(i, n); rb = n - 1 - r; l = max(rb, c)
                chaves[i] = (l, c if rb == l else l + (l - rb))        # caminho do "L": topo da esquerda p/ direita, depois desce
            self.lm[n] = {}
            for l in range(n):
                cel = sorted([i for i in chaves if chaves[i][0] == l], key=lambda i: chaves[i][1])
                for j, i in enumerate(cel): self.lm[n][i] = (l, j)
        ig = lambda s: (Esp(0.25), T(s, it=False), Esp(0.25))
        self.el = {s: Equacao(T(s, it=False), 64) for s in ("He", "Ne", "Ar")}
        self.lab_sub = {(n, l): Equacao(T(f"{n}{self.LETRA[l]}", it=False), 42) for (n, l) in self.YS}
        self.lab_l = {l: Equacao(Seq(T("ℓ"), *ig("="), T(str(l))), 40) for l in range(3)}
        rng = np.random.default_rng(23)
        self.wf = {n: rng.uniform(0.35, 0.75, size=(2 * n * n, 4)) for n in (1, 2, 3)}
        self.wp = {n: rng.uniform(0, 2 * math.pi, size=(2 * n * n, 4)) for n in (1, 2, 3)}

    # ------------------------------------------------------------ estados auxiliares
    def vis(self, t):
        kHe = smooth((t - self.T_HE) / 0.8); kNe = smooth((t - self.T_NE) / 0.8); kAr = smooth((t - self.T_AR) / 0.8)
        return {1: 1.0, 2: 1 - kHe + kNe, 3: 1 - kHe + kAr}

    def q3d(self, t):
        """Ocupação dos lugares do 3d: 0 no argônio (2-8-8), 1 fora dele."""
        return 1 - smooth((t - self.T_AR) / 0.8) + smooth((t - self.T_CHEIO) / 0.8)

    def a_linha(self, n, t, v):
        a = 0.25 + 0.75 * v[n]
        if n < 3: a *= 1 - 0.6 * smooth((t - self.T_FOCO) / 1.0)
        return a * (1 - smooth((t - self.T_LIMPA) / 2.0))

    def transf(self, t):
        kl = smooth(t / self.D_LAY); m = smooth((t - self.T_MOVE) / self.D_MOVE)
        cx = self.CX + (self.X_AT - self.CX) * kl + (self.XF - self.X_AT) * m
        return cx, 1 + (self.S_AT - 1) * kl + (self.SF - self.S_AT) * m, self.DXD * kl

    def pos_cel(self, n, i, kr):
        x0, y0 = Stoner.celula(self, n, i)
        l, j = self.lm[n][i]
        x1 = self.XS0 + 24 + self.CW2 / 2 + j * (self.CW2 + self.GAP2); y1 = self.YS[(n, l)] - 16 - self.CH2 / 2
        return x0 + (x1 - x0) * kr, y0 + (y1 - y0) * kr

    # ------------------------------------------------------------ desenho
    def draw(self, cr, t):
        v = self.vis(t)
        pHe, pNe, pAr = (pulso(t, t0 + 0.9, 0.2, 1.2) for t0 in (self.T_HE, self.T_NE, self.T_AR))
        g = {1: pHe + pNe + pAr, 2: pNe + pAr, 3: pAr + pulso(t, self.T_FOCO + 1.0, 0.2, 1.4)}
        cx, s, dxd = self.transf(t)
        self.guias2(cr, t, v, cx, s, dxd)
        cr.save(); cr.translate(cx, self.CY); cr.scale(s, s); cr.translate(-self.CX, -self.CY)
        self.atomo2(cr, t, g, v)
        cr.restore()
        cr.save(); cr.translate(dxd, 0)
        self.niveis2(cr, t, g, v)
        self.rotulos2(cr, t, v, cx - dxd, s)
        cr.restore()

    def guias2(self, cr, t, v, cx, s, dxd):
        for n in (1, 2, 3):
            a = 0.55 * self.a_linha(n, t, v) * (0.25 + 0.75 * v[n])
            if a <= 0.01: continue
            kr = smooth((t - self.T_REL[n]) / self.D_REL)
            ang = math.radians(self.ANG[n]); R = self.RN[n] * s
            xa, ya = cx + R * math.cos(ang), self.CY - R * math.sin(ang)
            ym = np.mean([y for (nn, l), y in self.YS.items() if nn == n])
            xb = dxd + self.XN0 - 14 + (self.XS0 - self.XN0) * kr; yb = self.YN[n] + (ym - self.YN[n]) * kr
            dashed_line(cr, [(xa, ya), (xb, yb)], COR_NIVEL[n], a, 1.6, (3, 7)); cr.set_dash([])

    def atomo2(self, cr, t, g, v):
        tt = self.T22 + t
        kb = smooth((t - self.T_REG) / self.D_REG)
        for n in (3, 2, 1):
            kc = v[n]
            if kc <= 0.01: continue
            R, col, amax = self.RN[n], COR_NIVEL[n], (0.13, 0.16, 0.20)[n - 1]
            Ro = R * (1 + 0.10 * kb)
            gr = cairo.RadialGradient(self.CX, self.CY, 0, self.CX, self.CY, Ro)
            gr.add_color_stop_rgba(0.0, *col, 0.0)
            gr.add_color_stop_rgba(0.72 - 0.22 * kb, *col, 0.25 * amax * kc * (1 + 1.2 * kb))
            gr.add_color_stop_rgba(0.96 * R / Ro, *col, 0.75 * amax * kc * (1 + 0.8 * g[n]) * (1 + 0.3 * kb))
            gr.add_color_stop_rgba(1.0, *col, 0.0)
            cr.set_source(gr); cr.arc(self.CX, self.CY, Ro, 0, 2 * math.pi); cr.fill()
            traco_brilho(cr, lambda R=R: cr.arc(self.CX, self.CY, R - 2, 0, 2 * math.pi), col,
                         (0.30 + 0.45 * g[n]) * kc * (1 - 0.8 * kb), 1.6 + 1.4 * g[n], 0.6 + 2.2 * g[n])
        # órbitas fixas (anéis no plano horizontal), que se dissolvem na região
        ko = smooth((t - self.T_ORB) / 1.0) * (1 - smooth((t - self.T_REG) / 1.5))
        if ko > 0.01:
            us = np.linspace(0, 2 * math.pi, 181)
            for n in (1, 2, 3):
                R = self.RN[n]
                X, Y, D = self.tela(np.column_stack([R * np.cos(us), 0 * us, R * np.sin(us)]), tt)
                cr.save(); cr.set_dash([3, 7]); cr.new_path(); cr.move_to(X[0], Y[0])
                for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
                cr.set_source_rgba(*COR_NIVEL[n], 0.85 * ko); cr.set_line_width(2.6); cr.stroke(); cr.restore()
        # elétrons: fixos na casca até T_REG, depois vagam dentro da região (direção e raio)
        kw = smooth((t - self.T_REG) / self.D_REG)
        els = []
        for n in (1, 2, 3):
            if v[n] <= 0.01: continue
            P = self.pos[n].copy()
            if kw > 0:
                f, p = self.wf[n], self.wp[n]; tw = t - self.T_REG
                W = np.column_stack([np.sin(f[:, k] * tw + p[:, k]) - np.sin(p[:, k]) for k in range(3)])
                P = P + 0.55 * kw * W; P /= np.linalg.norm(P, axis=1)[:, None]
                rr = 1 + 0.10 * kw * np.sin(f[:, 3] * 1.7 * tw + p[:, 3])
                P = P * rr[:, None]
            X, Y, D = self.tela(self.RN[n] * P, tt)
            q = self.q3d(t)
            for i in range(len(P)):
                a = v[n] * (q if n == 3 and self.lm[3][i // 2][0] == 2 else 1.0)
                if a > 0.01: els.append((D[i], X[i], Y[i], a))
        els.sort()
        for d, x, y, a in els:
            if d < 0: electron(cr, x, y, 0.75 * a, 1.0)
        ion(cr, self.CX, self.CY, R_ION)
        for d, x, y, a in els:
            if d >= 0: electron(cr, x, y, a, 1.0)

    def niveis2(self, cr, t, g, v):
        for n in (1, 2, 3):
            ar = self.a_linha(n, t, v)
            if ar <= 0.01: continue
            col = COR_NIVEL[n]
            kr = smooth((t - self.T_REL[n]) / self.D_REL)
            for l in range(n):
                y = self.YN[n] + (self.YS[(n, l)] - self.YN[n]) * kr
                x0 = self.XN0 + (self.XS0 - self.XN0) * kr; x1 = self.XN1 + (self.XS1 - self.XN1) * kr
                al = ar * (1.0 if l == 0 else smooth(4 * kr))
                gl = pulso(t, self.T_ELL[l] + 0.3, 0.2, 1.2) if n == 3 else 0.0
                nivel(cr, x0, x1, y, col, 0.95 * al, 5.0, 1.0 + 2.0 * g[n] + 2.5 * gl)
                if gl > 0.01: halo_traco(cr, lambda: (cr.move_to(x0, y), cr.line_to(x1, y)), GOLD, al * gl, 5.0)
            w, h = self.CW + (self.CW2 - self.CW) * kr, self.CH + (self.CH2 - self.CH) * kr
            dx = self.DX + (self.DX2 - self.DX) * kr
            for i in range(n * n):
                x, y = self.pos_cel(n, i, kr)
                l = self.lm[n][i][0]
                rrect(cr, x - w / 2, y - h / 2, w, h, 10)
                cr.set_source_rgba(*col, (0.08 + 0.10 * g[n]) * ar); cr.fill_preserve()
                cr.set_source_rgba(*col, (0.35 + 0.4 * g[n]) * ar); cr.set_line_width(1.6 + 1.2 * g[n]); cr.stroke()
                go = pulso(t, self.T_GNOM[l], 0.25, 0.9) + (pulso(t, self.T_ELL[l] + 0.3, 0.2, 1.2) if n == 3 else 0.0)
                if go > 0.01: halo_traco(cr, lambda: rrect(cr, x - w / 2, y - h / 2, w, h, 10), GOLD, ar * min(go, 1.0), 5.0)
                q = self.q3d(t) if n == 3 and l == 2 else 1.0
                for sg in (-1, 1):
                    if q < 0.99:
                        cr.new_sub_path(); cr.arc(x + sg * dx, y, R_E * 0.85, 0, 2 * math.pi)
                        cr.set_source_rgba(*NAVY, 0.55 * ar * (1 - q)); cr.set_line_width(1.8); cr.stroke()
                    if q > 0.01: electron(cr, x + sg * dx, y, ar * q, 0.6 + 0.4 * q)

    def rotulos2(self, cr, t, v, cx, s):
        ks = 1 - smooth((t - self.T_SAI) / 1.0)
        if ks > 0.01:
            x, y = self.EQ_POS; self.eq.draw(cr, x, y, a=ks)
            for n in (1, 2, 3):
                ar = ks * (0.25 + 0.75 * v[n])
                self.lab_n[n].draw(cr, self.XR, self.YN[n], ha="l", a=ar)
                self.lab_N[n].draw(cr, self.XR, self.YN[n] - self.DYN, ha="l", a=ar)
        for nome, t0, t1 in (("He", self.T_HE + 0.6, self.T_NE + 0.2), ("Ne", self.T_NE + 0.6, self.T_AR + 0.2),
                             ("Ar", self.T_AR + 0.6, self.T_CHEIO + 0.4)):
            a = smooth((t - t0) / 0.6) * (1 - smooth((t - t1) / 0.6))
            if a > 0.01: self.el[nome].draw(cr, cx, self.CY - self.RN[3] * s - 70 + 10 * (1 - smooth((t - t0) / 0.6)), a=a)
        for idx, (n, l) in enumerate(sorted(self.YS)):
            a = smooth((t - self.T_LAB - 0.25 * idx) / 0.6) * self.a_linha(n, t, v)
            gl = pulso(t, self.T_ELL[l] + 0.3, 0.2, 1.2) if n == 3 else 0.0
            if a > 0.01: self.lab_sub[(n, l)].draw(cr, self.XS1 + 22, self.YS[(n, l)], ha="l", a=a, glow=gl)
            if n == 3:
                a2 = smooth((t - self.T_ELL[l]) / 0.6) * (1 - smooth((t - self.T_LIMPA) / 2.0))
                if a2 > 0.01:
                    self.lab_l[l].draw(cr, self.XS1 + 90, self.YS[(n, l)] + 10 * (1 - smooth((t - self.T_ELL[l]) / 0.6)), ha="l", a=a2, glow=gl)


MODOS = {"stoner": Stoner, "subniveis": Subniveis}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
