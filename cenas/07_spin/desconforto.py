"""Vídeo 10 (spin), "As limitações", 2º trecho: o desconforto de Pauli (começa em "embora seu princípio...").
Só os 2/3 à ESQUERDA (x < 1280): o 1/3 direito é da foto do Pauli. Rótulos em estilo.tipo (vocabulário da p27).

spin_02_desconforto (23 s):
    A 0–7,5   a regra, "matemática": tabela de conjuntos (n, ℓ, m_ℓ, m_s) centrada; o 1º elétron (1, 0, 0, +½);
              um 2º chega com o mesmo conjunto -> colchete dourado + ✗ (treme, vermelho); o m_s dele vira −½ -> ✓.
    B 7,5–11  "faltava uma explicação física": o ✓ sai e um "?" dourado surge sobre a tabela.
    C 11–14,8 "por que camadas?": a tabela desliza para a direita; entra o neônio plano (2-8) à esquerda; as camadas
              pulsam uma a uma e ganham um "?".
    D 14,8–23 "de onde vinha o 4º número?": a coluna m_s pulsa e o "?" da tabela vai para cima dela; "evitar a
              sobreposição": sem o m_s (fantasma) a linha 2 sobe e coincide com a linha 1; o m_s volta e as separa.
Física: o 4º número de 1924 era de dois valores (Pauli); o nome m_s e ±½ são notação moderna, como na p27.
Uso:
    .venv/bin/python cenas/07_spin/desconforto.py renders/07_spin/spin_02_desconforto.mp4
    .venv/bin/python cenas/07_spin/desconforto.py previews/s02 --frames 4.3,9,14,19.6
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
from estilo import *
from bohr import pulso, fade_group
from zeeman_stark import certo, errado, VERMELHO
from exclusao import Exclusao
from valencia import Valencia

C1 = COR_NIVEL[1]


class Desconforto:
    DUR = 23.0
    YH, Y1, Y2 = 400.0, 500.0, 580.0
    DX_A, DX_C = -232.0, 110.0
    SC, XC0, YC0 = 1.3, 840.0, 490.0                         # a tabela é a da p27 ampliada ×1,3
    # A
    T_HEAD, T_R1, T_R2, T_BRK, T_X, T_MORF, T_OK = 0.2, 1.0, 2.5, 3.6, 4.1, 5.2, 5.8
    # B
    T_OKSAI, T_Q, T_QP = 7.6, 8.0, (10.0,)
    # C
    T_DESL, D_DESL = 11.0, 1.2
    CX, CY, S_AT = 300.0, 560.0, 1.25
    T_AT, T_CAM, T_QA = 11.6, (12.6, 13.3), 13.9
    # D
    T_MS, T_QMOVE = 15.2, 15.6
    T_SOBE, D_SOBE, T_DESCE = 18.9, 0.6, 20.6

    def __init__(self):
        self.ex = Exclusao()
        self.va = Valencia()
        self.q = Equacao(T("?", it=False), 72, GOLD)
        self.COL = self.ex.COL; self.COLH = self.ex.COLH

    def dx(self, t):
        return self.DX_A + (self.DX_C - self.DX_A) * smooth((t - self.T_DESL) / self.D_DESL)

    # ------------------------------------------------------------ tabela (coordenadas locais da p27)
    def cabecalho(self, cr, t):
        kh = smooth((t - self.T_HEAD) / 0.6); dy = 10 * (1 - kh)
        gms = pulso(t, self.T_MS + 0.3, 0.3, 2.0) + pulso(t, self.T_DESCE + 1.0, 0.2, 1.2)
        for c in ("(", "n", ",1", "l", ",2", "m", ",3", "s", ")"):
            self.ex.hd[c].draw(cr, self.COLH.get(c, self.COL[c]), self.YH + dy, a=kh, glow=gms if c == "s" else 0.0)
        kl = smooth((t - self.T_HEAD - 0.3) / 0.8)
        if kl > 0.01:
            x0, x1 = self.COL["("] - 70, self.COL[")"] + 24
            cr.set_source_rgba(*NAVY, 0.18 * kl); cr.rectangle(x0, self.YH + 46, (x1 - x0) * kl, 1.6); cr.fill()

    def linha(self, cr, t, y, t0, s_val, a_s=1.0, glow=0.0, verm=0.0, shake=0.0):
        k = smooth((t - t0) / 0.5)
        if k <= 0.01: return
        yy = y + 10 * (1 - k)
        for c in ("(", ",1", ",2", ",3", ")"):
            self.ex.pont[c[0]].draw(cr, self.COL[c], yy, a=k, glow=glow)
        for c, v in (("n", 1), ("l", 0), ("m", 0)):
            self.ex.val[("i", v)].draw(cr, self.COL[c], yy, a=k, glow=glow)
        for sg, w in s_val:
            if w * a_s > 0.01: self.ex.val[("s", sg)].draw(cr, self.COL["s"], yy, a=k * w * a_s, glow=glow + 0.8 * (1 - w))
        xe = self.ex.XMARK
        brilho(cr, xe, yy, 32, VERMELHO, 0.5 * verm)
        brilho(cr, xe, yy, 30, C1, 0.5 * pulso(t, t0 + 0.5, 0.1, 0.6))
        electron(cr, xe + shake, yy, k, 0.9)

    def tabela(self, cr, t):
        self.cabecalho(cr, t)
        # deslocamento da linha 2 (sobreposição) e fantasma do m_s
        ks = smooth((t - self.T_SOBE) / self.D_SOBE) * (1 - smooth((t - self.T_DESCE) / self.D_SOBE))
        a_s = 1 - 0.75 * smooth((t - self.T_SOBE + 0.3) / 0.6) * (1 - smooth((t - self.T_DESCE - 0.2) / 0.6))
        gms = pulso(t, self.T_MS + 0.3, 0.3, 2.0) + pulso(t, self.T_DESCE + 1.0, 0.2, 1.2)
        self.linha(cr, t, self.Y1, self.T_R1, ((1, 1.0),), a_s=a_s, glow=0.0)
        km = smooth((t - self.T_MORF) / 0.5)
        verm = smooth((t - self.T_X + 0.1) / 0.3) * (1 - smooth((t - self.T_MORF) / 0.6))
        sh = pulso(t, self.T_X, 0.05, 0.7) * 6 * math.sin(2 * math.pi * 9 * t)
        y2 = self.Y2 - (self.Y2 - self.Y1) * ks
        self.linha(cr, t, y2, self.T_R2, ((1, 1 - km), (-1, km)), a_s=a_s, verm=verm, shake=sh,
                   glow=pulso(t, self.T_OK, 0.2, 1.2))
        # valores m_s com brilho quando a coluna é citada
        if gms > 0.01:
            for y, sg in ((self.Y1, 1), (y2, -1)):
                self.ex.val[("s", sg)].draw(cr, self.COL["s"], y, a=a_s, glow=1.5 * gms)
        # colchete + ✗, depois ✓
        kb = smooth((t - self.T_BRK) / 0.5) * (1 - smooth((t - self.T_MORF) / 0.5))
        xb = self.COL[")"] + 34
        if kb > 0.01:
            ym = self.Y1 + (self.Y2 - self.Y1) * kb
            traco_brilho(cr, lambda: (cr.move_to(xb - 16, self.Y1), cr.line_to(xb, self.Y1), cr.line_to(xb, ym),
                                      cr.line_to(xb - 16 * kb, ym)), GOLD, kb, 4.0, 1.0)
        kx = smooth((t - self.T_X) / 0.4) * (1 - smooth((t - self.T_MORF) / 0.5))
        errado(cr, self.COL[")"] + 82, (self.Y1 + self.Y2) / 2, a=kx, s=0.85)
        kc = smooth((t - self.T_OK) / 0.5) * (1 - smooth((t - self.T_OKSAI) / 0.6))
        certo(cr, self.COL[")"] + 70, self.Y2, a=kc, s=0.8)
        # "?" da regra: sobre o centro da tabela, depois sobre a coluna m_s
        aq = smooth((t - self.T_Q) / 0.6)
        if aq > 0.01:
            km_ = smooth((t - self.T_QMOVE) / 1.0)
            x0 = (self.ex.XMARK + self.COL[")"]) / 2
            xq = x0 + (self.COL["s"] - x0) * km_
            yq = self.YH - 80 + 10 * km_
            gq = 0.8 + 1.5 * pulso(t, self.T_Q + 0.5, 0.2, 1.2) + sum(1.5 * pulso(t, tp, 0.2, 1.2) for tp in self.T_QP)
            gq += 1.5 * pulso(t, self.T_QMOVE + 1.0, 0.2, 1.2) + 1.5 * pulso(t, self.T_DESCE + 1.0, 0.2, 1.2)
            self.q.draw(cr, xq, yq, "c", aq, glow=gq)

    # ------------------------------------------------------------ átomo (neônio plano, 2-8)
    def atomo(self, cr, t):
        ka = smooth((t - self.T_AT) / 0.8)
        if ka <= 0.01: return
        occ = self.va.occ_de((2, 8))
        anel = {1: (1.0, 1.0), 2: (1.0, 1.0)}
        g = {n: pulso(t, tc + 0.3, 0.2, 1.2) for n, tc in zip((1, 2), self.T_CAM)}
        def f():
            self.va.atomo(cr, t, self.CX, self.CY, self.S_AT, occ, anel)
            for n in (1, 2):
                if g[n] > 0.01:
                    R = self.va.RB[n] * self.S_AT
                    halo_traco(cr, lambda R=R: cr.arc(self.CX, self.CY, R, 0, 2 * math.pi), COR_NIVEL[n], g[n], 4.5)
                    for j in range(2 if n == 1 else 8):
                        brilho(cr, *self.va.anel_xy(self.CX, self.CY, self.S_AT, n, j, t), 40, COR_NIVEL[n], 0.5 * g[n])
        fade_group(cr, ka, f)
        aq = smooth((t - self.T_QA) / 0.6)
        if aq > 0.01:
            self.q.draw(cr, self.CX, self.CY - 270, "c", aq, glow=0.8 + 1.5 * pulso(t, self.T_QA + 0.5, 0.2, 1.2))

    def draw(self, cr, t):
        self.atomo(cr, t)
        cr.save(); cr.translate(self.dx(t) + self.XC0, self.YC0); cr.scale(self.SC, self.SC)
        cr.translate(-self.XC0, -self.YC0); self.tabela(cr, t); cr.restore()


if __name__ == "__main__":
    out = sys.argv[1]
    st = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Desconforto(), out, st)
