"""Vídeo 09 (Pauli): o quarto número de dois valores e o princípio da exclusão (fim de 1924).
Rótulos em estilo.tipo (cinza). Fundo branco. Só os 2/3 à ESQUERDA (x < 1280): o 1/3 direito é da foto do Pauli.
Uma linha do tempo única de 37 s, renderizada em duas fatias que emendam (quadro parado na junção):

    dois_valores (p26, 0–17 s) Camada n = 2 como diagrama de estados: fileiras 2s (1 célula) e 2p (3 células),
        cada célula = um trio (n, ℓ, m_ℓ) com UM lugar. Contagem n² = 4 ✗ (Stoner pede 8). Ao lado, o nível s
        num campo B: os três números preveem um nível só (m_ℓ = 0), mas ele se divide em dois (a duplicação do
        Zeeman anômalo). Junto, cada célula se divide em dois lugares, com os dois valores do 4º número (+½, −½),
        e a contagem vira 2n² = 8 ✓.
    exclusao (p27, 17–37 s; 20 s) O painel do campo sai; a fileira 1s (cheia) aparece; o diagrama encolhe para a
        esquerda e abre espaço para a TABELA DE CONJUNTOS à direita:
        - o conjunto genérico (n, ℓ, m_ℓ) aparece no alto; fios dourados ligam cada número do trio (2, 1, −1) à sua
          letra; o parêntese se abre e entra o m_s (fio dourado a partir do +½; todos os ±½ pulsam);
        - cada elétron que ocupa um lugar ganha uma linha da tabela: o trio da célula e o ±½ do lugar voam para as
          colunas (n, ℓ, m_ℓ, m_s); 1s, 2s, 2p (ordem de Hund) -> 10 linhas, todas diferentes;
        - um 11º elétron chega à célula (2, 1, 1): a linha dele seria (2, 1, 1, −½), idêntica à última; colchete
          dourado liga as duas, ✗, ele é repelido; os números da linha se transformam em (3, 0, 0, +½), o elétron
          voa para o 3s (como no sódio) e ✓; síntese: as 11 linhas e os 11 lugares pulsam em sequência.

Física: o 4º número de Pauli (1924) era uma "dupla-valência" do elétron, não o spin (Uhlenbeck e Goudsmit, 1925):
por isso nada de setas ↑↓. O nome m_s e os valores ±½ são a notação moderna (Pauli, 1925, usou no campo forte
m_ℓ e mais ±½, o que coincide). O nível que se divide é um nível s (ℓ = 0) num campo fraco: E = g μB B m_j com
g = 2 (o de cima é +½); a separação na tela é qualitativa. Ordem dos 2p pela regra de Hund (todos +½, depois −½).
Uso:
    .venv/bin/python cenas/06_pauli/exclusao.py dois_valores renders/06_pauli/pauli_26_dois_valores.mp4
    .venv/bin/python cenas/06_pauli/exclusao.py exclusao renders/06_pauli/pauli_27_exclusao.mp4
    .venv/bin/python cenas/06_pauli/exclusao.py exclusao previews/px27 --frames 4,9,13,17
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import cairo
from estilo import *
from bohr import pulso
from zeeman_stark import certo, errado, VERMELHO
from campos import vet

MENOS = "−"


def num(v, id=None):
    return T(str(v) if v >= 0 else MENOS + str(-v), it=False, id=id)


def meio(sinal, id=None):
    """+½ ou −½ (fração empilhada)."""
    return Seq(T("+" if sinal > 0 else MENOS, it=False), Frac(T("1", it=False), T("2", it=False)), id=id)


def meio_inline(sinal):
    """+½ / −½ numa linha só (tabela de conjuntos); o tipógrafo espaça o "+" como operador binário."""
    if sinal > 0: return Seq(T("+", it=False), Esp(-0.24), T("½", it=False))
    return T(MENOS + "½", it=False)


def tupla(n, l, m, s=None):
    itens = [T("(", it=False), num(n, "n"), T(",", it=False), Esp(0.3), num(l, "l"), T(",", it=False), Esp(0.3), num(m, "m")]
    if s is not None: itens += [T(",", it=False), Esp(0.3), meio(s, "s")]
    return Seq(*itens, T(")", it=False))


def bez(p0, p1, p2, p3, u):
    v = 1 - u
    return (v ** 3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u ** 3 * p3[0],
            v ** 3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u ** 3 * p3[1])


class Exclusao:
    INI, DUR = 0.0, 17.0
    # diagrama de estados (coordenadas da p26)
    X0, CW, CH, GAP, DX = 215.0, 210.0, 96.0, 30.0, 52.0
    ES = 1.35                                                  # escala do elétron (close-up)
    Y = {"3s": 205.0, "2p": 445.0, "2s": 685.0, "1s": 925.0}
    XLAB = 175.0
    # p26
    T_ROW = {"2s": 0.3, "2p": 0.9}
    T_CONTA, T_N4, T_X1 = 2.6, 4.1, 5.0
    CONTA_POS, MARCA_POS = (1010.0, 255.0), (1200.0, 255.0)
    T_ZEE, T_B, T_SPLIT, D_SPLIT = 6.0, 7.2, 7.6, 1.8
    XZ0, XZ1, DZ = 985.0, 1185.0, 40.0
    T_DUP = {"2s": 9.8, "2p": 10.4}
    T_VAL, T_OK = 11.6, 13.0
    # p27 (tempo global)
    T_SAI, T_1S = 17.2, 17.6
    T_ENC, D_ENC, S_ENC, X_ENC, Y_ENC = 18.0, 1.3, 0.62, -38.2, 189.7   # diagrama encolhe: x' = s·x + tx
    T_HEAD = 19.2
    T_LINK, D_LINK = (19.7, 20.2, 20.7), 1.5
    T_MS, T_MS_LINK = 21.5, 22.2
    T_FILA0, DT_FILA, D_FLY = 23.4, 0.45, 0.6
    T_IN, T_CHEGA = 28.5, 29.6
    P_IN0, P_IN1, P_REP = (965.0, 100.0), (952.0, 445.0), (980.0, 330.0)
    T_TUP, T_BRK, T_X2, T_REP = 29.7, 30.1, 30.5, 31.0
    T_3S, T_MORF, T_VOO, D_VOO, T_OK2 = 31.3, 31.5, 31.6, 1.4, 33.2
    T_SINT = 33.9
    # tabela de conjuntos (coordenadas de tela)
    YH = 140.0
    COL = {"(": 655.0, "n": 702.0, ",1": 724.0, "l": 782.0, ",2": 804.0, "m": 872.0, ",3": 904.0, "s": 978.0, ")": 1032.0}
    COLH = {",1": 731.0, ",2": 810.0, ",3": 914.0}                  # vírgulas do cabeçalho (letras mais largas)
    XMARK = 604.0
    YF = [228.0, 292.0, 374.0, 438.0, 520.0, 584.0, 648.0, 712.0, 776.0, 840.0]
    YF_IN = 932.0

    def __init__(self):
        self.cel = {"1s": [(1, 0, 0)], "2s": [(2, 0, 0)], "2p": [(2, 1, -1), (2, 1, 0), (2, 1, 1)], "3s": [(3, 0, 0)]}
        self.eq_tri = {k: [Equacao(tupla(*q), 38) for q in v] for k, v in self.cel.items()}
        self.eq_val = {s: Equacao(meio(s), 34) for s in (1, -1)}
        self.eq_row = {k: Equacao(T(k, it=False), 52) for k in self.Y}
        ig = lambda s: (Esp(0.25), T(s, it=False), Esp(0.25))
        self.eq4 = Equacao(Seq(Idx(T("n"), sup=T("2")), *ig("="), T("4", it=False)), 72)
        self.eq8 = Equacao(Seq(T("2", it=False), Idx(T("n"), sup=T("2")), *ig("="), T("8", it=False)), 72)
        self.eqB = Equacao(T("B"), 56)
        # tabela: cabeçalho (60 px) e valores (40 px)
        self.hd = {"(": T("(", it=False), "n": T("n"), ",1": T(",", it=False), "l": T("ℓ"), ",2": T(",", it=False),
                   "m": Idx(T("m"), sub=T("ℓ")), ",3": T(",", it=False), "s": Idx(T("m"), sub=T("s")), ")": T(")", it=False)}
        self.hd = {k: Equacao(v, 64) for k, v in self.hd.items()}
        self.pont = {k: Equacao(T(k[0], it=False), 44) for k in ("(", ",", ")")}
        self.val = {}
        for v in (-1, 0, 1, 2, 3): self.val[("i", v)] = Equacao(num(v), 44)
        for s in (1, -1): self.val[("s", s)] = Equacao(meio_inline(s), 44)
        # ordem de ocupação (Hund) = ordem das linhas da tabela: (fileira, célula, sinal)
        self.filas = ([("1s", 0, 1), ("1s", 0, -1), ("2s", 0, 1), ("2s", 0, -1)] + [("2p", j, 1) for j in range(3)]
                      + [("2p", j, -1) for j in range(3)])
        self.tf = {o: self.T_FILA0 + self.DT_FILA * i for i, o in enumerate(self.filas)}
        self.te = {o: self.tf[o] for o in self.filas if o[0] != "1s"}
        self.te[("1s", 0, 1)] = self.te[("1s", 0, -1)] = -1.0     # 1s já cheio (aparece com a fileira)
        self.te[("3s", 0, 1)] = self.T_VOO + self.D_VOO
        self.ordem_sint = self.filas + [("3s", 0, 1)]

    # ------------------------------------------------------------ geometria
    def xc(self, j): return self.X0 + self.CW / 2 + j * (self.CW + self.GAP)

    def lugar(self, row, j, s): return self.xc(j) + (-self.DX if s > 0 else self.DX), self.Y[row]

    def kenc(self, t): return smooth((t - self.T_ENC) / self.D_ENC)

    def trans(self, t):
        k = self.kenc(t)
        return 1 - (1 - self.S_ENC) * k, self.X_ENC * k, self.Y_ENC * k

    def tela(self, t, x, y):
        s, tx, ty = self.trans(t); return s * x + tx, s * y + ty

    def es(self, t): return self.ES + (1 / self.S_ENC - self.ES) * self.kenc(t)

    def ft(self, t): return 1 + 0.25 * self.kenc(t)           # o texto do diagrama encolhe menos que o desenho

    def y_tri(self, row): return self.Y[row] - self.CH / 2 - 30

    def y_val(self, row): return self.Y[row] + self.CH / 2 + 34

    def fonte_tri(self, t, row, j, id):
        """Centro na tela do número id do trio da célula (row, j)."""
        x, y = self.xc(j), self.y_tri(row)
        cx, cy = self.eq_tri[row][j].centro(id, x, y)
        f = self.ft(t)
        return self.tela(t, x + (cx - x) * f, y + (cy - y) * f)

    def fonte_val(self, t, row, j, sg):
        x, _ = self.lugar(row, j, sg)
        return self.tela(t, x, self.y_val(row))

    # ------------------------------------------------------------ visibilidade das fileiras
    def a_row(self, row, j, t):
        if row in ("2s", "2p"): return smooth((t - self.T_ROW[row] - 0.3 * j) / 0.6)
        if row == "1s": return smooth((t - self.T_1S) / 0.8)
        return smooth((t - self.T_3S) / 0.6)

    def kdup(self, row, j, t):
        if row in ("1s", "3s"): return 1.0
        return smooth((t - self.T_DUP[row] - 0.25 * j) / 0.6)

    # ------------------------------------------------------------ desenho
    def draw(self, cr, tl):
        t = self.INI + tl
        s, tx, ty = self.trans(t)
        cr.save()
        if s != 1.0: cr.translate(tx, ty); cr.scale(s, s)
        self.diagrama(cr, t)
        self.intruso(cr, t)
        cr.restore()
        self.contagem(cr, t)
        self.zeeman(cr, t)
        if t > self.T_HEAD: self.conjuntos(cr, t)

    def txt(self, cr, eq, x, y, f, **kw):
        """Texto do diagrama com escala extra f em torno da âncora (compensa o encolhimento)."""
        if f == 1.0: eq.draw(cr, x, y, **kw); return
        cr.save(); cr.translate(x, y); cr.scale(f, f); eq.draw(cr, 0, 0, **kw); cr.restore()

    def g_link(self, t, i):
        return pulso(t, self.T_LINK[i] + 0.55, 0.15, 1.0)

    def g_fila(self, t, o):
        """Pulso no diagrama quando a linha da tabela de o é escrita (só depois da p26)."""
        return pulso(t, self.tf[o] + 0.1, 0.15, 0.7) if o in self.tf and t > 17.0 else 0.0

    def diagrama(self, cr, t):
        g_ne = pulso(t, self.te[("2p", 2, -1)] + 0.7, 0.2, 1.3)
        f = self.ft(t); es = self.es(t)
        gms = pulso(t, self.T_MS_LINK + 0.6, 0.2, 1.0)                     # todos os ±½ = valores de m_s
        for row, cels in self.cel.items():
            a_lab = self.a_row(row, 0, t)
            if a_lab > 0.01:
                self.txt(cr, self.eq_row[row], self.XLAB, self.Y[row], f, ha="r", a=a_lab)
            n = cels[0][0]; col = COR_NIVEL[n]
            for j, q in enumerate(cels):
                a = self.a_row(row, j, t)
                if a <= 0.01: continue
                x, y = self.xc(j), self.Y[row]
                s = 0.7 + 0.3 * a; w, h = self.CW * s, self.CH * s
                # pulsos: contagem (p26), duplicação, Ne cheio, conflito
                gc = pulso(t, self.T_CONTA + 0.35 * (j + (1 if row == "2p" else 0)), 0.15, 0.6) if row in ("2s", "2p") else 0.0
                gd = pulso(t, self.T_DUP.get(row, -9) + 0.25 * j + 0.3, 0.2, 0.9)
                gn = g_ne if n == 2 else 0.0
                gx = self.g_dup(t) if (row, j) == ("2p", 2) else 0.0
                tracejado = row == "3s" and t < self.te[("3s", 0, 1)]
                rrect(cr, x - w / 2, y - h / 2, w, h, 12 * s)
                cr.set_source_rgba(*col, (0.08 + 0.10 * (gn + gc)) * a * (0.4 if tracejado else 1)); cr.fill_preserve()
                if tracejado: cr.set_dash([5, 6])
                cr.set_source_rgba(*col, (0.40 + 0.4 * (gn + gc)) * a); cr.set_line_width(1.8 + 1.2 * gn); cr.stroke()
                cr.set_dash([])
                if gc + gn > 0.01:
                    halo_traco(cr, lambda: rrect(cr, x - w / 2, y - h / 2, w, h, 12 * s), col, min(gc + gn, 1) * a, 3.0)
                if gd + gx > 0.01:
                    halo_traco(cr, lambda: rrect(cr, x - w / 2, y - h / 2, w, h, 12 * s), GOLD, min(gd + gx, 1) * a, 5.0)
                # trio (n, ℓ, m_ℓ) acima; números pulsam com os fios do cabeçalho, as linhas da tabela e a síntese
                kt = smooth((t - self.T_ROW.get(row, self.T_1S if row == "1s" else self.T_3S) - 0.3 * j - 0.5) / 0.6)
                if row == "1s": kt = a
                gf = max(self.g_fila(t, (row, j, 1)), self.g_fila(t, (row, j, -1)))
                gsn = max(self.g_sint(row, j, 1, t), self.g_sint(row, j, -1, t))
                termos = None
                if (row, j) == ("2p", 0) and t > 19.0:
                    termos = {id: {"glow": self.g_link(t, i)} for i, id in enumerate("nlm")}
                if kt > 0.01:
                    self.txt(cr, self.eq_tri[row][j], x, self.y_tri(row) + 8 * (1 - kt), f, a=kt,
                             glow=gx + gf + gsn, termos=termos)
                # lugares
                kd = self.kdup(row, j, t)
                for sg in (1, -1):
                    xs = x + (-self.DX if sg > 0 else self.DX) * kd
                    te = self.te.get((row, j, sg))
                    ke = 1.0 if te is not None and te < 0 else (smooth((t - te) / 0.45) if te is not None else 0.0)
                    yd = y - 70 * (1 - ke) if te is not None and te >= 0 and row != "3s" else y
                    av = 0.55 * a * (1 - ke)
                    if av > 0.01 and (kd > 0.01 or sg > 0):
                        cr.new_sub_path(); cr.arc(xs, y, R_E * 0.85 * es, 0, 2 * math.pi)
                        cr.set_source_rgba(*NAVY, av); cr.set_line_width(1.8); cr.stroke()
                    gfs = self.g_fila(t, (row, j, sg)); gss = self.g_sint(row, j, sg, t)
                    if ke > 0.01:
                        age = t - te if te >= 0 else 9.0
                        brilho(cr, xs, yd, 44, col, 0.55 * pulso(age, 0.35, 0.15, 0.7) + 0.5 * (gss + (gfs if row == "1s" else 0)))
                        electron(cr, xs, yd, a * ke, es * (0.6 + 0.4 * ke))
                    # valor do 4º número abaixo do lugar
                    kv = 1.0 if row in ("1s", "3s") else smooth((t - self.T_VAL - 0.12 * (2 * j + (sg < 0)) - (0 if row == "2s" else 0.3)) / 0.6)
                    kv *= a
                    if kv > 0.01:
                        gv = gfs + gss + gms + (gx if sg < 0 else 0.0)
                        if (row, j, sg) == ("2p", 0, 1): gv += pulso(t, self.T_MS_LINK + 0.55, 0.15, 1.0)
                        self.txt(cr, self.eq_val[sg], xs, self.y_val(row) + 8 * (1 - kv), f, a=kv, glow=gv)

    def g_sint(self, row, j, sg, t):
        o = (row, j, sg)
        if o not in self.ordem_sint: return 0.0
        return pulso(t, self.T_SINT + 0.1 * self.ordem_sint.index(o), 0.15, 0.6)

    def g_dup(self, t):
        return smooth((t - self.T_BRK) / 0.4) * (1 - smooth((t - self.T_3S) / 0.6))

    # ------------------------------------------------------------ p26: contagem e campo
    def contagem(self, cr, t):
        sai = 1 - smooth((t - self.T_SAI) / 0.8)
        x, y = self.CONTA_POS
        k4 = smooth((t - self.T_N4) / 0.6) * (1 - smooth((t - self.T_OK) / 0.6))
        if k4 > 0.01: self.eq4.draw(cr, x, y + 10 * (1 - smooth((t - self.T_N4) / 0.6)), a=k4 * sai)
        k8 = smooth((t - self.T_OK) / 0.6) * sai
        if k8 > 0.01: self.eq8.draw(cr, x, y + 10 * (1 - smooth((t - self.T_OK) / 0.6)), a=k8,
                                    glow=pulso(t, self.T_OK + 0.6, 0.2, 1.2))
        kx = smooth((t - self.T_X1) / 0.5) * (1 - smooth((t - self.T_OK) / 0.5))
        errado(cr, *self.MARCA_POS, a=kx, s=0.9)
        kc = smooth((t - self.T_OK - 0.4) / 0.5) * sai
        certo(cr, *self.MARCA_POS, a=kc, s=0.9)

    def zeeman(self, cr, t):
        sai = 1 - smooth((t - self.T_SAI) / 0.8)
        k = smooth((t - self.T_ZEE) / 1.0) * sai
        if k <= 0.01: return
        y = self.Y["2s"]; col = COR_NIVEL[2]
        xa = self.xc(0) + self.CW / 2 + 14
        dashed_line(cr, [(xa, y), (xa + (self.XZ0 - 14 - xa) * smooth((t - self.T_ZEE) / 1.0), y)], col, 0.55 * k, 1.6, (3, 7))
        cr.set_dash([])
        kB = smooth((t - self.T_SPLIT) / self.D_SPLIT)
        gs = pulso(t, self.T_SPLIT + self.D_SPLIT, 0.2, 1.2) + pulso(t, self.T_DUP["2s"] + 0.3, 0.2, 0.9)
        if kB > 0.01:                                             # previsão dos 3 números: um nível só
            cr.save(); cr.set_dash([10, 9]); cr.move_to(self.XZ0, y); cr.line_to(self.XZ1, y)
            cr.set_source_rgba(*NAVY, 0.45 * k * kB); cr.set_line_width(2.0); cr.stroke(); cr.restore()
        for sg in (1, -1):
            yy = y - sg * self.DZ * kB
            nivel(cr, self.XZ0, self.XZ1, yy, col, 0.95 * k, 5.0, 1.0 + 2.0 * gs, frac=smooth((t - self.T_ZEE) / 1.0))
            if gs > 0.01:
                halo_traco(cr, lambda yy=yy: (cr.move_to(self.XZ0, yy), cr.line_to(self.XZ1, yy)), GOLD, k * min(gs, 1), 5.0)
            kv = smooth((t - self.T_VAL - 0.2 * (sg < 0)) / 0.6) * sai
            if kv > 0.01: self.eq_val[sg].draw(cr, self.XZ1 + 40, yy, ha="c", a=kv)
        kb = smooth((t - self.T_B) / 0.6) * sai
        if kb > 0.01: vet(cr, self.eqB, (self.XZ0 + self.XZ1) / 2, y - 120 + 8 * (1 - smooth((t - self.T_B) / 0.6)), a=kb)

    # ------------------------------------------------------------ p27: o 11º elétron (no diagrama)
    def pos_intruso(self, t):
        m1 = smooth((t - self.T_IN) / (self.T_CHEGA - self.T_IN))
        x = self.P_IN0[0] + (self.P_IN1[0] - self.P_IN0[0]) * m1
        y = self.P_IN0[1] + (self.P_IN1[1] - self.P_IN0[1]) * m1
        mr = smooth((t - self.T_REP) / 0.5)
        x += (self.P_REP[0] - self.P_IN1[0]) * mr; y += (self.P_REP[1] - self.P_IN1[1]) * mr
        mv = smooth((t - self.T_VOO) / self.D_VOO)
        if mv > 0:
            x1, y1 = self.lugar("3s", 0, 1)
            x, y = bez(self.P_REP, (self.P_REP[0], 90.0), (x1 + 260, 60.0), (x1, y1), mv)
        return x, y

    def intruso(self, cr, t):
        if t < self.T_IN or t >= self.te[("3s", 0, 1)]: return
        x, y = self.pos_intruso(t)
        k_in = smooth((t - self.T_IN) / 0.5)
        sh = pulso(t, self.T_X2, 0.05, 0.7) * 6 * math.sin(2 * math.pi * 9 * t)
        verm = smooth((t - self.T_X2 + 0.1) / 0.3) * (1 - smooth((t - self.T_REP - 0.4) / 0.5))
        brilho(cr, x, y, 46, VERMELHO, 0.55 * verm)
        brilho(cr, x, y, 40, COR_NIVEL[2], 0.25 * (1 - verm) * k_in)
        electron(cr, x + sh, y, k_in, self.es(t))

    # ------------------------------------------------------------ p27: tabela de conjuntos (coordenadas de tela)
    def linha(self, cr, y, vals, a, glow=0.0, voando=None, kpont=1.0):
        """Uma linha (n, ℓ, m_ℓ, m_s). vals: {col: (chave, alfa)}; voando: colunas ainda em voo (não desenha)."""
        for k in ("(", ",1", ",2", ",3", ")"):
            self.pont[k[0]].draw(cr, self.COL[k], y, a=a * kpont, glow=glow)
        for c, (chave, ac) in vals.items():
            if voando and c in voando: continue
            if ac > 0.01: self.val[chave].draw(cr, self.COL[c], y, a=a * ac, glow=glow)

    def conjuntos(self, cr, t):
        # cabeçalho (n, ℓ, m_ℓ) -> (n, ℓ, m_ℓ, m_s)
        kh = smooth((t - self.T_HEAD) / 0.6)
        kms = smooth((t - self.T_MS) / 0.8)
        dy = 10 * (1 - kh)
        for i, c in enumerate(("(", "n", ",1", "l", ",2", "m")):
            g = self.g_link(t, "nlm".index(c)) if c in "nlm" else 0.0
            self.hd[c].draw(cr, self.COLH.get(c, self.COL[c]), self.YH + dy, a=kh, glow=g)
        xp = self.COLH[",3"] + (self.COL[")"] - self.COLH[",3"]) * kms
        self.hd[")"].draw(cr, xp, self.YH + dy, a=kh)
        if kms > 0.01:
            self.hd[",3"].draw(cr, self.COLH[",3"], self.YH, a=kms)
            gm = pulso(t, self.T_MS + 0.8, 0.2, 1.2) + pulso(t, self.T_MS_LINK + 0.55, 0.15, 1.0)
            gm += 0.8 * (1 - smooth((t - self.T_MS - 1.6) / 1.0)) * kms
            self.hd["s"].draw(cr, self.COL["s"], self.YH + 12 * (1 - kms), a=kms, glow=gm)
        # filete sob o cabeçalho
        kl = smooth((t - self.T_HEAD - 0.3) / 0.8)
        if kl > 0.01:
            x0, x1 = self.COL["("] - 70, self.COL[")"] + 24
            cr.set_source_rgba(*NAVY, 0.18 * kl); cr.rectangle(x0, self.YH + 46, (x1 - x0) * kl, 1.6); cr.fill()
        # fios dourados: números do trio (2, 1, −1) -> letras; +½ -> m_s
        for i, c in enumerate("nlm"):
            self.fio(cr, t, self.T_LINK[i], self.fonte_tri(t, "2p", 0, c), (self.COL[c], self.YH + 30))
        self.fio(cr, t, self.T_MS_LINK, self.fonte_val(t, "2p", 0, 1), (self.COL["s"], self.YH + 32))
        # linhas da tabela (uma por elétron)
        for i, o in enumerate(self.filas):
            t0 = self.tf[o]
            if t < t0: continue
            row, j, sg = o
            n, l, m = self.cel[row][j]
            y = self.YF[i]
            kp = smooth((t - t0) / 0.3)
            vals = {"n": (("i", n), 1.0), "l": (("i", l), 1.0), "m": (("i", m), 1.0), "s": (("s", sg), 1.0)}
            ks = [smooth((t - t0 - 0.06 * q) / self.D_FLY) for q in range(4)]
            voando = [c for q, c in enumerate("nlms") if ks[q] < 1.0]
            g = self.g_sint(row, j, sg, t) + pulso(t, t0 + self.D_FLY + 0.2, 0.1, 0.6)
            if i == len(self.filas) - 1: g += self.g_dup(t)
            self.linha(cr, y, vals, 1.0, glow=g, voando=voando, kpont=kp)
            for q, c in enumerate("nlms"):
                if ks[q] >= 1.0 or ks[q] <= 0.0: continue
                src = self.fonte_val(t, row, j, sg) if c == "s" else self.fonte_tri(t, row, j, c)
                dst = (self.COL[c], y)
                u = ks[q]
                px, py = bez(src, (src[0] + 120, src[1] - 60), (dst[0] - 80, dst[1] - 40), dst, u)
                sc0 = (34 if c == "s" else 38) * self.trans(t)[0] * self.ft(t) / 44
                sc = sc0 + (1 - sc0) * u
                cr.save(); cr.translate(px, py); cr.scale(sc, sc)
                self.val[vals[c][0]].draw(cr, 0, 0, a=0.4 + 0.6 * smooth(u * 3), glow=0.8 * (1 - u))
                cr.restore()
            # elétron da linha
            ke = smooth((t - t0 - self.D_FLY + 0.1) / 0.35)
            if ke > 0.01:
                brilho(cr, self.XMARK, y, 30, COR_NIVEL[n], 0.5 * pulso(t, t0 + self.D_FLY, 0.1, 0.6) + 0.5 * self.g_sint(row, j, sg, t))
                electron(cr, self.XMARK, y, ke, 0.9 * (0.6 + 0.4 * ke))
        self.fila_intruso(cr, t)

    def fio(self, cr, t, t0, src, dst):
        k = smooth((t - t0) / 0.55); a = 1 - smooth((t - t0 - self.D_LINK) / 0.5)
        if k <= 0.01 or a <= 0.01: return
        p1 = (src[0] + 40, src[1] - 170); p2 = (dst[0] - 40, dst[1] + 160)
        pts = [bez(src, p1, p2, dst, k * q / 60) for q in range(61)]
        def path():
            cr.move_to(*pts[0])
            for p in pts[1:]: cr.line_to(*p)
        cr.save(); cr.set_dash([2, 7])
        traco_brilho(cr, path, GOLD, 0.9 * a, 2.6, 0.8)
        cr.restore(); cr.set_dash([])
        brilho(cr, pts[-1][0], pts[-1][1], 16, GOLD, 0.8 * a)

    def fila_intruso(self, cr, t):
        if t < self.T_TUP: return
        y = self.YF_IN
        k = smooth((t - self.T_TUP) / 0.5)
        novo = {"n": 3, "l": 0, "m": 0}
        vals = {}
        for q, c in enumerate("nlms"):
            km = smooth((t - self.T_MORF - 0.25 * q) / 0.5)
            velho = ("s", -1) if c == "s" else ("i", {"n": 2, "l": 1, "m": 1}[c])
            novo_ = ("s", 1) if c == "s" else ("i", novo[c])
            vals[c] = (velho, km)
        gd = self.g_dup(t)
        g_ok = pulso(t, self.T_OK2, 0.2, 1.2) + self.g_sint("3s", 0, 1, t)
        for k_ in ("(", ",1", ",2", ",3", ")"):
            self.pont[k_[0]].draw(cr, self.COL[k_], y + 10 * (1 - k), a=k, glow=gd + g_ok)
        for q, c in enumerate("nlms"):
            velho, km = vals[c]
            novo_ = ("s", 1) if c == "s" else ("i", novo[c])
            if 1 - km > 0.01: self.val[velho].draw(cr, self.COL[c], y + 10 * (1 - k) - 14 * km, a=k * (1 - km), glow=gd)
            if km > 0.01: self.val[novo_].draw(cr, self.COL[c], y + 14 * (1 - km), a=km, glow=g_ok + 0.8 * (1 - km))
        # elétron da linha: vermelho no conflito, navy depois
        verm = smooth((t - self.T_X2 + 0.1) / 0.3) * (1 - smooth((t - self.T_MORF) / 0.6))
        brilho(cr, self.XMARK, y, 32, VERMELHO, 0.5 * verm)
        brilho(cr, self.XMARK, y, 30, COR_NIVEL[3], 0.5 * g_ok)
        electron(cr, self.XMARK, y, k, 0.9)
        # colchete dourado ligando as duas linhas iguais, ✗; depois ✓
        kb = smooth((t - self.T_BRK) / 0.5) * (1 - smooth((t - self.T_3S) / 0.5))
        if kb > 0.01:
            xb, y0, y1 = self.COL[")"] + 34, self.YF[-1], y
            ym = y0 + (y1 - y0) * kb
            traco_brilho(cr, lambda: (cr.move_to(xb - 16, y0), cr.line_to(xb, y0), cr.line_to(xb, ym),
                                      cr.line_to(xb - 16 * kb, ym)), GOLD, kb, 4.0, 1.0)
        kx = smooth((t - self.T_X2) / 0.4) * (1 - smooth((t - self.T_3S) / 0.5))
        errado(cr, self.COL[")"] + 82, (self.YF[-1] + y) / 2, a=kx, s=0.85)
        kc = smooth((t - self.T_OK2) / 0.5)
        certo(cr, self.COL[")"] + 70, y, a=kc, s=0.8)


class DoisValores(Exclusao):
    INI, DUR = 0.0, 17.0


class Excl(Exclusao):
    INI, DUR = 17.0, 20.0


MODOS = {"dois_valores": DoisValores, "exclusao": Excl}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
