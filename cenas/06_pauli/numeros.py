"""Vídeo 09 (Pauli): os três números quânticos (n, ℓ, m_ℓ) da velha teoria quântica. Estilo com brilho.

Modos:
    tres_numeros            p11. com rótulos (estilo.tipo, cinza): cabeçalhos n, ℓ, m_ℓ, valores na árvore, E, L⃗, B⃗.
    tres_numeros_sem_texto  a mesma cena sem nenhum texto (não renderizada por padrão).

Uma cena cumulativa em três atos, com o átomo à esquerda e a árvore de níveis à direita:
    1. n   (0–20 s): órbitas de Bohr n = 1, 2, 3 + escada de níveis; duas vezes emissão 3 -> 2 (Hα) e reabsorção.
    2. ℓ   : n = 1, 2 saem; a órbita n = 3 troca (crossfade) entre ℓ = 2, 1, 0 (b/a = (ℓ + 1)/n, semieixo menor
             dourado, como na p08) e o nível n = 3 se abre em 3 subníveis (cada forma acende o seu).
    3. m_ℓ : a câmera sobe 18° e a órbita deita (vetor L aparece); o campo B liga e cada subnível ℓ se abre em
             2ℓ + 1 (1 + 3 + 5 = 9 = n²); a ℓ = 2 passa pelas 5 orientações da p10 (m = 2 … −2) e cada uma acende a sua
             linha. Síntese: as 5 orientações em fantasma e as colunas n, ℓ, m da árvore pulsam em sequência.

Física:
    Níveis de Bohr em escala real (E ∝ −1/n²; 43 px/eV). Subníveis de Sommerfeld abaixo do nível de Bohr, com as
    razões reais ΔE ∝ −(n/k − 3/4), k = ℓ + 1: 0,25 : 0,75 : 2,25 (ℓ = 2, 1, 0); escala ampliada (~10⁵×, real
    ~10⁻⁴ eV). Zeeman normal: ΔE = μB·B·m, mesmo espaçamento em todos os ℓ (escala ampliada). Inclinação
    semiclássica cos θ = m/ℓ (|L| = ℓħ, como na p10; o moderno é m/√(ℓ(ℓ+1))). No H real a estrutura fina separa
    por j (Dirac), não por ℓ; a fórmula de Sommerfeld acerta os números por coincidência. Escala das órbitas
    a = 70·n (real ∝ n²) e períodos T ∝ a^1,5 no desenho, como na p08.
Uso:
    .venv/bin/python cenas/06_pauli/numeros.py tres_numeros renders/06_pauli/pauli_11_tres_numeros.mov
    .venv/bin/python cenas/06_pauli/numeros.py tres_numeros previews/pn11 --frames 7,20,33,38
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group, fx_antecipa, fx_estouro, fx_implosao, fx_chegada, foton_sai, foton_chega
from sommerfeld import elipse
from elipses import eletron_kep, e_de, pos_kep
from campos import vet

C3 = COR_NIVEL[3]
PHI = math.radians(18)


def proj(cx, cy, p, phi):
    """(x, y para cima, z para o observador) -> tela, câmera elevada de phi."""
    x, y, z = p
    return cx + x, cy - (y * math.cos(phi) - z * math.sin(phi)), y * math.sin(phi) + z * math.cos(phi)


def troca(t, t0):
    """Elétron sai (0,4 s), 0,2 s vazio, reaparece crescendo (0,6 s)."""
    o = 1 - smooth((t - t0) / 0.4); i = smooth((t - t0 - 0.6) / 0.6)
    return o, i, 0.6 + 0.4 * i


class TresNumeros:
    DUR = 52.0
    ROT = True
    # átomo
    CX, CY, AP = 560.0, 540.0, 70.0                 # a = AP·n
    HB = 86.0                                       # px por ħ (vetor L, como na p10)
    # árvore de níveis
    XC = {"n": (1110.0, 1270.0), "l": (1370.0, 1510.0), "m": (1610.0, 1750.0)}
    YN = {1: 960.0, 2: 470.6, 3: 380.0}             # E ∝ −1/n² (n = 3 em 380, n = 1 em 960; 48 px/eV)
    S_L, D_M = 240.0, 24.0                          # px por unidade de (n/k − 3/4); px por μB·B
    # tempos
    T_AT, T_ORB, T_LAD = 0.3, (0.5, 0.9, 1.3), (0.9, 1.3, 1.7)
    T_N3 = 3.0
    T_SW = (5.0, 8.4, 13.2, 17.2)                   # emissão 3 -> 2, absorção 2 -> 3, de novo (656 nm)
    N_SW = (3, 2, 3, 2, 3)                          # órbita entre as trocas
    T_SAI12 = 18.4                                  # n = 1 e 2 saem (até 20 s só o n, pedido do Eudão)
    T_SPL, D_SPL = 20.0, 1.4                        # nível n = 3 se abre em ℓ
    T_SEMI = 21.0
    T_LS = (21.8, 23.6, 25.4)                       # estados ℓ = 2, 1, 0 (crossfade)
    T_LSIN, T_LVOLTA = 27.2, 29.8                   # as 3 formas juntas; volta à ℓ = 2
    T_TILT, D_TILT = 31.2, 2.0
    T_B, D_B = 33.6, 1.8
    T_Q = 35.6                                      # eixo com marcas, projeção, trava em m = 2
    T_MS = (37.2, 38.8, 40.4, 42.0)                 # trocas para m = 1, 0, −1, −2
    ORDEM = [2, 1, 0, -1, -2]
    T_FIM = 43.6
    T_COL = (44.6, 45.6, 46.6)                      # pulsos das colunas n, ℓ, m

    def __init__(self):
        self.T3 = self.per(3)
        self.lam = 46 * 656.3 / 700; self.cf = wl_rgb(656.3)
        self.yl = {l: self.YN[3] + self.S_L * (3 / (l + 1) - 0.75) for l in (0, 1, 2)}
        # fase do elétron (anomalia média, anti-horário) em cada troca de órbita
        w = lambda n: 2 * math.pi / self.per(n)
        self.th_sw, th, t0 = [], 0.0, 0.0
        for j, ts in enumerate(self.T_SW):
            th += w(self.N_SW[j]) * (ts - t0); t0 = ts; self.th_sw.append(th)
        self.M0 = self.th_sw[-1] - w(3) * self.T_SW[-1]  # fase da n = 3 depois da última reabsorção
        # (tempo, ponto, direção, emissão?) de cada fóton
        self.fot = []
        for j, ts in enumerate(self.T_SW):
            th = self.th_sw[j]; em = self.N_SW[j] == 3
            n = 3 if em else 2; c, s_ = math.cos(th), math.sin(th)
            self.fot.append((ts, self.xy(n, th), (c, -s_) if em else (-c, s_), em, th))
        if self.ROT:
            r = lambda s, tam=52: Equacao(T(s), tam)
            self.h_n, self.h_l = r("n"), r("ℓ")
            self.h_m = Equacao(Idx(T("m"), sub=T("ℓ")), 52)
            self.E, self.L, self.B = r("E"), r("L"), r("B")
            self.v_n = {n: Equacao(T(str(n), it=False), 36) for n in (1, 2, 3)}
            self.v_l = {l: Equacao(T(str(l), it=False), 34) for l in (0, 1, 2)}
            self.v_m = {m: Equacao(T(("−" if m < 0 else "") + str(abs(m)), it=False), 26) for m in range(-2, 3)}

    def per(self, n): return 4.0 * (n / 2) ** 1.5
    def xy(self, n, th): return self.CX + self.AP * n * math.cos(th), self.CY - self.AP * n * math.sin(th)
    def M(self, t): return 2 * math.pi * t / self.T3 + self.M0      # anomalia média da n = 3 (atos 2 e 3)
    def ym(self, l, m, k=1.0): return self.yl[l] - self.D_M * m * k

    # -------------------------------------------------------------- ato 1: elétron de Bohr
    def eletron_bohr(self, cr, t):
        segs = []                                   # (n, th(t), alfa, escala)
        w = lambda n: 2 * math.pi / self.per(n)
        ts = (0.0,) + self.T_SW + (1e9,); ths = [0.0] + self.th_sw
        for j, n in enumerate(self.N_SW):
            t0, t1 = ts[j], ts[j + 1]
            if not (t0 + (0.6 if j else 0) <= t < t1 + 0.4): continue
            a_in, s_in = (troca(t, t0)[1:] if j else (1.0, 1.0))
            a_out = troca(t, t1)[0] if t >= t1 else 1.0
            segs.append((n, lambda tt, j=j, n=n, t0=t0: ths[j] + w(n) * (tt - t0), a_in * a_out, s_in))
        for n, th, a, s in segs:
            if a <= 0.01: continue
            ths = [th(tt) for tt in np.linspace(t - 0.24, t, 16)]
            pts = np.array([self.xy(n, x) for x in ths])
            rastro_curvo(cr, pts, a, s); electron(cr, *pts[-1], a, s)

    # -------------------------------------------------------------- ato 2: formas (ℓ)
    def semieixo(self, cr, k, al, g=0.0):
        if al <= 0.01: return
        a = 3 * self.AP; b = a * k / 3; cx = self.CX - a * e_de(k, 3)
        traco_brilho(cr, lambda: (cr.move_to(cx, self.CY), cr.line_to(cx, self.CY - b)), GOLD, al, 3.5, 1.0 + 2.0 * g)
        cr.arc(cx, self.CY - b, 6.0, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, al); cr.fill()

    def estados_l(self, t):
        """[(ℓ, peso)] dos estados ℓ visíveis com o elétron (crossfade de 0,6 s)."""
        i = sum(1 for tl in self.T_LS[1:] if t >= tl)
        seq = [2, 1, 0]
        if i > 0:
            c = smooth((t - self.T_LS[i]) / 0.6)
            if c < 1: return [(seq[i - 1], 1 - c), (seq[i], c)]
        cur = seq[i]
        if t >= self.T_LVOLTA:                      # volta para a ℓ = 2
            c = smooth((t - self.T_LVOLTA) / 0.6)
            return [(0, 1 - c), (2, c)] if c < 1 else [(2, 1.0)]
        return [(cur, 1.0)]

    def ato2(self, cr, t, a_semi):
        a = 3 * self.AP; N = (self.CX, self.CY)
        est = self.estados_l(t)
        # síntese do ato: as outras formas aparecem a 60% e pulsam
        ks = smooth((t - self.T_LSIN) / 0.8) * (1 - smooth((t - self.T_LVOLTA) / 0.8))
        gl = {l: pulso(t, self.T_LSIN + 0.6 + 0.6 * j, 0.15, 1.0) for j, l in enumerate((2, 1, 0))}
        pres = {l: w for l, w in est}
        for l in (2, 1, 0):
            al = max(pres.get(l, 0.0), 0.6 * ks)
            if al > 0.01:
                elipse(cr, N, a, a * (l + 1) / 3, 0.0, C3, 0.95 * al, 4.0, 1.0 + 2.0 * gl[l])
                self.semieixo(cr, l + 1, al * a_semi, gl[l])
        ion(cr, *N, 13)
        for l, w in est:
            eletron_kep(cr, N, a, e_de(l + 1, 3), 0.0, t, self.T3, self.M0, w)
        return est, gl

    # -------------------------------------------------------------- ato 3: orientação (m)
    def orbita3d(self, cr, L, e1, e2, phi, u_e, a, g=0.0, eletron=True):
        R = 3 * self.AP
        def pt(u):
            return proj(self.CX, self.CY, tuple(R * (math.cos(u) * e1[j] + math.sin(u) * e2[j]) for j in range(3)), phi)
        P = [pt(u) for u in np.linspace(0, 2 * math.pi, 241)]
        def metade(frente):
            segs, cur = [], []
            for x, y, z in P:
                if (z >= -1e-6) == frente: cur.append((x, y))
                elif cur: segs.append(cur); cur = []
            if cur: segs.append(cur)
            return segs
        def tr(segs):
            for s in segs:
                cr.move_to(*s[0])
                for q in s[1:]: cr.line_to(*q)
        xe, ye, ze = pt(u_e)
        traco_brilho(cr, lambda: tr(metade(False)), C3, 0.40 * a, 3.5, 0.5)
        if eletron and ze < -1e-6: electron(cr, xe, ye, 0.75 * a, 1.0)
        ion(cr, self.CX, self.CY, 13)
        xL, yL, _ = proj(self.CX, self.CY, tuple(2 * self.HB * c for c in L), phi)
        seta_brilho(cr, self.CX, self.CY, xL, yL, NAVY, a, 5.0, 20, 0.6)
        traco_brilho(cr, lambda: tr(metade(True)), C3, 0.95 * a, 4.0, 1.0 + 2.0 * g)
        if eletron and ze >= -1e-6: electron(cr, xe, ye, a, 1.0)
        return xL, yL

    @staticmethod
    def base_th(th):
        return (math.sin(th), math.cos(th), 0.0), (math.cos(th), -math.sin(th), 0.0), (0.0, 0.0, 1.0)

    def estados_m(self, t):
        i = sum(1 for tm in self.T_MS if t >= tm)
        cur = self.ORDEM[i]
        if i > 0:
            c = smooth((t - self.T_MS[i - 1]) / 0.6)
            if c < 1: return [(self.ORDEM[i - 1], 1 - c), (cur, c)]
        return [(cur, 1.0)]

    def ato3(self, cr, t):
        s = smooth((t - self.T_TILT) / self.D_TILT)
        phi = PHI * s
        u_e = -self.M(t)
        kB = smooth((t - self.T_B) / self.D_B)
        kq = smooth((t - self.T_Q) / 0.8)
        # campo B: linhas verticais dos lados, de baixo para cima
        for dx in (-360, -300, 300, 360):
            if kB <= 0: break
            X = self.CX + dx; h = 300
            cr.move_to(X, self.CY + h); cr.line_to(X, self.CY + h - 2 * h * kB)
            cr.set_source_rgba(*NAVY, 0.45); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            if kB > 0.55:
                ah = smooth((kB - 0.55) / 0.2)
                cr.move_to(X, self.CY - 9); cr.line_to(X - 7, self.CY + 7); cr.line_to(X + 7, self.CY + 7); cr.close_path()
                cr.set_source_rgba(*NAVY, 0.6 * ah); cr.fill()
        dashed_line(cr, [(self.CX, self.CY + 290), (self.CX, self.CY - 290)], NAVY, 0.30 * kB, 1.6, (3, 7))
        hq = self.HB * math.cos(PHI)
        for m in range(-2, 3):
            if kq > 0.01: tick(cr, self.CX, self.CY - m * hq, vertical=False, a=kq, size=11)
        if t < self.T_Q:                            # a órbita deita: normal z -> y
            c, sn = math.cos(s * math.pi / 2), math.sin(s * math.pi / 2)
            L = (0.0, sn, c); e1 = (1.0, 0.0, 0.0); e2 = (0.0, -c, sn)
            self.orbita3d(cr, L, e1, e2, phi, u_e, 1.0)
            return [(2, 1.0)], s
        kf = smooth((t - self.T_FIM) / 1.2)
        if kf > 0.01:
            for m in range(-2, 3):
                fade_group(cr, 0.22 * kf, lambda m=m: self.orbita3d(cr, *self.base_th(math.acos(m / 2)), PHI, u_e, 1.0, eletron=False))
        est = self.estados_m(t)
        for m, w in est:
            def f(m=m):
                xL, yL = self.orbita3d(cr, *self.base_th(math.acos(m / 2)), PHI, u_e, 1.0)
                if kq > 0.01:
                    dashed_line(cr, [(xL, yL), (self.CX, yL)], NAVY, 0.5 * kq, 1.6, (3, 7))
                    traco_brilho(cr, lambda: (cr.move_to(self.CX, self.CY), cr.line_to(self.CX, yL)), GOLD, kq, 3.5, 1.0)
                    cr.arc(self.CX, yL, 6, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, kq); cr.fill()
            fade_group(cr, w, f)
        p = pulso(t, self.T_Q, 0.15, 1.0)
        if p > 0.01: brilho(cr, self.CX, self.CY - 2 * hq, 34, GOLD, p)
        return est, 1.0

    # -------------------------------------------------------------- árvore de níveis
    def arvore(self, cr, t, est_l, est_m):
        xn0, xn1 = self.XC["n"]; xl0, xl1 = self.XC["l"]; xm0, xm1 = self.XC["m"]
        a12 = 1 - smooth((t - self.T_SAI12) / 1.0)
        gc = [pulso(t, tc, 0.2, 1.4) for tc in self.T_COL]
        g3 = pulso(t, self.T_N3, 0.15, 1.0)
        # coluna n
        for n in (1, 2, 3):
            al = smooth((t - self.T_LAD[n - 1]) / 0.8) * (a12 if n < 3 else 1.0)
            if al > 0.01:
                frac = smooth((t - self.T_LAD[n - 1]) / 0.8)
                nivel(cr, xn0, xn1, self.YN[n], COR_NIVEL[n], 0.95 * al, 4.5, 1.0 + 2.0 * (g3 if n == 3 else 0) + 1.5 * gc[0], frac)
        # setas de transição 3 -> 2 e 2 -> 3 (cor do fóton)
        xs = (xn0 + xn1) / 2
        for ts, _, _, em, _ in self.fot:
            if em:
                ae = smooth((t - ts) / 0.3) * (1 - smooth((t - ts - 2.0) / 0.6))
                if ae > 0.01: seta_brilho(cr, xs, self.YN[3] + 4, xs, self.YN[2] - 4, self.cf, ae, 4.6, 20, 1.0)
            else:
                aa = smooth((t - ts + 0.3) / 0.3) * (1 - smooth((t - ts - 1.4) / 0.6))
                if aa > 0.01: seta_brilho(cr, xs, self.YN[2] - 4, xs, self.YN[3] + 4, self.cf, aa, 4.6, 20, 1.0)
        # coluna ℓ: o nível n = 3 se abre
        ks = smooth((t - self.T_SPL) / self.D_SPL)
        if ks > 0.01:
            for l in (0, 1, 2):
                y = self.YN[3] + (self.yl[l] - self.YN[3]) * ks
                dashed_line(cr, [(xn1 + 8, self.YN[3]), (xl0 - 8, y)], NAVY, 0.35 * ks, 1.6, (3, 7))
                nivel(cr, xl0, xl1, y, C3, 0.95 * smooth(ks / 0.3), 4.5, 1.0 + 1.5 * gc[1] + 1.5 * est_l[1].get(l, 0))
            for l, w in est_l[0]:
                halo_traco(cr, lambda l=l: (cr.move_to(xl0, self.yl[l]), cr.line_to(xl1, self.yl[l])), C3, 0.9 * w, 6.0)
        # coluna m: cada ℓ se abre em 2ℓ + 1 com o campo
        kB = smooth((t - self.T_B) / self.D_B)
        if kB > 0.01:
            for l in (0, 1, 2):
                for m in range(-l, l + 1):
                    y = self.ym(l, m, kB)
                    dashed_line(cr, [(xl1 + 8, self.yl[l]), (xm0 - 8, y)], NAVY, 0.30 * kB, 1.4, (3, 7))
                    nivel(cr, xm0, xm1, y, C3, 0.95 * smooth(kB / 0.3), 3.5, 1.0 + 1.5 * gc[2])
            if t >= self.T_Q:
                for m, w in est_m:
                    y = self.ym(2, m)
                    halo_traco(cr, lambda y=y: (cr.move_to(xm0, y), cr.line_to(xm1, y)), C3, 0.9 * w, 5.0)
                halo_traco(cr, lambda: (cr.move_to(xl0, self.yl[2]), cr.line_to(xl1, self.yl[2])), C3, 0.45, 6.0)

    def rotulos(self, cr, t, est_m):
        xn0, xn1 = self.XC["n"]; xl0, xl1 = self.XC["l"]; xm0, xm1 = self.XC["m"]
        yh = 290.0
        a12 = 1 - smooth((t - self.T_SAI12) / 1.0)
        # eixo E
        ae = smooth((t - self.T_LAD[0]) / 0.8)
        if ae > 0.01:
            arrow(cr, 1040, 990, 1040, 340, CINZA_EQ, ae, 3.0, 14)
            self.E.draw(cr, 1040, 302, "c", ae)
        # cabeçalhos das colunas
        k = smooth((t - 1.0) / 0.7); self.h_n.draw(cr, (xn0 + xn1) / 2, yh + 10 * (1 - k), "c", k)
        k = smooth((t - self.T_SPL - 0.6) / 0.7); self.h_l.draw(cr, (xl0 + xl1) / 2, yh + 10 * (1 - k), "c", k)
        k = smooth((t - self.T_B - 0.6) / 0.7); self.h_m.draw(cr, (xm0 + xm1) / 2, yh + 10 * (1 - k), "c", k)
        # valores
        for n in (1, 2, 3):
            al = smooth((t - self.T_LAD[n - 1] - 0.3) / 0.6) * (a12 if n < 3 else 1.0)
            self.v_n[n].draw(cr, xn0 - 16, self.YN[n] + 12, "r", al)
        kl = smooth((t - self.T_SPL - self.D_SPL) / 0.6)
        for l in (0, 1, 2):
            self.v_l[l].draw(cr, (xl0 + xl1) / 2, self.yl[l] - 22, "c", kl)
        km = smooth((t - self.T_B - self.D_B) / 0.6)
        for l in (0, 1, 2):
            for m in range(-l, l + 1):
                self.v_m[m].draw(cr, xm1 + 30, self.ym(l, m) + 8, "c", km)
        # átomo: B e L
        vet(cr, self.B, self.CX + 330, self.CY - 335, smooth((t - self.T_B - 1.0) / 0.7))
        s = smooth((t - self.T_TILT) / self.D_TILT)
        aL = smooth((t - self.T_TILT - 0.8 * self.D_TILT) / 0.6)
        if aL > 0.01:
            ests = est_m if t >= self.T_Q else [(2, 1.0)]
            for m, w in ests:
                th = math.acos(m / 2)
                xL, yL, _ = proj(self.CX, self.CY, (2 * self.HB * math.sin(th), 2 * self.HB * math.cos(th), 0.0), PHI * s)
                dx, dy = xL - self.CX, yL - self.CY; d = math.hypot(dx, dy) or 1
                vet(cr, self.L, xL + 30 * dx / d + 30, yL + 30 * dy / d + 8, aL * w)

    # -------------------------------------------------------------- quadro
    def draw(self, cr, t):
        a12 = 1 - smooth((t - self.T_SAI12) / 1.0)
        g3 = pulso(t, self.T_N3, 0.15, 1.0)
        est_l, gl, est_m = [], {}, []
        if t < self.T_SPL:                                       # ato 1
            for n in (1, 2, 3):
                fr = smooth((t - self.T_ORB[n - 1]) / 0.9)
                al = a12 if n < 3 else 1.0
                orbita_estacionaria(cr, self.CX, self.CY, self.AP * n, COR_NIVEL[n], 0.95 * al, 4.0, 1.0 + 2.0 * (g3 if n == 3 else 0), fr)
            fade_group(cr, smooth((t - self.T_AT) / 0.8), lambda: ion(cr, self.CX, self.CY, 13))
            for ts, p, d, em, th in self.fot:
                if em:
                    fx_antecipa(cr, p, t, ts, self.cf)
                    fx_estouro(cr, p, t, ts, self.cf, th)
                    foton_sai(cr, p, d, t, ts, self.cf, self.lam, 520)
                    fx_chegada(cr, self.xy(2, th + 2 * math.pi / self.per(2) * 0.6), t, ts + 0.6, COR_NIVEL[2])
                else:
                    foton_chega(cr, p, d, t, ts - 0.5, self.cf, self.lam, 520)
                    fx_implosao(cr, p, t, ts, self.cf, th)
                    fx_chegada(cr, self.xy(3, th + 2 * math.pi / self.T3 * 0.6), t, ts + 0.6, C3)
            self.eletron_bohr(cr, t)
        elif t < self.T_TILT:                                    # ato 2
            a_semi = smooth((t - self.T_SEMI) / 0.8) * (1 - smooth((t - self.T_LVOLTA - 0.6) / 0.8))
            est_l, gl = self.ato2(cr, t, a_semi)
        else:                                                    # ato 3
            est_m, _ = self.ato3(cr, t)
        # halos dos subníveis ℓ só a partir do primeiro estado
        el = est_l if self.T_LS[0] <= t < self.T_TILT else []
        self.arvore(cr, t, (el, gl), est_m)
        if self.ROT: self.rotulos(cr, t, est_m)


class TresNumerosSemTexto(TresNumeros):
    ROT = False


MODOS = {"tres_numeros": TresNumeros, "tres_numeros_sem_texto": TresNumerosSemTexto}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
