"""Vídeo 09 (Pauli), seção "Elétrons em órbitas elípticas": átomos em campos externos (Stark e Zeeman).
Sem texto no vídeo. Estilo com brilho.

Modos:
    campos   p09. três fontes empilhadas, cada uma com sua janela de espectro (uma linha só). O campo liga em uma
                  de cada vez: placas (campo elétrico) -> a linha vira dupla; eletroímã -> tripla; eletroímã em outra
                  linha -> padrão complexo (6). Síntese: as três pulsam juntas.

Física (padrões reais, escala ampliada):
    Dupla  : Na D2 (589,0 nm) no campo elétrico, Stark QUADRÁTICO. O ²P3/2 se separa em |m| = 1/2 e 3/2:
             ΔE = −½[α0 + α2 (3m² − J(J+1))/(J(2J−1))] E², com Δα0 = α0(3p) − α0(3s) ≈ 359 − 162 = 197 u.a.,
             α2(3p3/2) ≈ −88 u.a. -> |m| = 3/2: −½(197 − 88) = −55; |m| = 1/2: −½(197 + 88) = −143 (ambas para o
             vermelho). Intensidades (observação transversal): 3/8 e 5/8. Deslocamento ∝ E².
    Tripla : Cd 643,8 nm, Zeeman normal: 0, ±μB·B (1 : 2 : 1).
    Complexa: Na D2 no campo magnético, Zeeman anômalo: ±1/3, ±1, ±5/3 μB·B (4 : 3 : 1).
    Escala: reais ~0,02 nm (Zeeman, 1 T) e ~0,01 nm (Stark, 100 kV/cm); aqui ~100–200 px.
Uso:
    .venv/bin/python cenas/06_pauli/campos.py campos renders/06_pauli/pauli_09_campos.mp4
    .venv/bin/python cenas/06_pauli/campos.py campos previews/pc09 --frames 7,17
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from zeeman_stark import janela, linhas, fonte_luz, CD, NA_D2
from sommerfeld import kepler_E, elipse

COBRE = hexc("#c2803a")
STARK_D2 = [(-55 / 143, 3 / 8), (-1.0, 5 / 8)]          # posição em energia (negativa = para o vermelho)


# ------------------------------------------------------------------ aparelhos (sem texto)
def linhas_campo(cr, x, y, k, a=1.0, xs=(-58, -29, 0, 29, 58), h=58):
    """Linhas de campo verticais entre os polos/placas (de cima para baixo), crescendo com k, seta no meio."""
    if a <= 0.01 or k <= 0: return
    for dx in xs:
        X = x + dx
        cr.move_to(X, y - h); cr.line_to(X, y - h + 2 * h * k)
        cr.set_source_rgba(*NAVY, 0.45 * a); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        if k > 0.55:
            ah = smooth((k - 0.55) / 0.2)
            cr.move_to(X, y + 44); cr.line_to(X - 7, y + 28); cr.line_to(X + 7, y + 28); cr.close_path()
            cr.set_source_rgba(*NAVY, 0.6 * a * ah); cr.fill()


def placas(cr, x, y, a=1.0):
    """Capacitor: duas placas de metal horizontais, acima e abaixo da fonte."""
    if a <= 0.01: return
    def f():
        for yy in (y - 92, y + 66):
            metal_slab(cr, x - 95, yy, 190, 26)
    fade_group(cr, a, f)


def eletroima(cr, x, y, a=1.0):
    """Eletroímã em C: polos acima e abaixo da fonte, culatra à esquerda com bobina (cobre)."""
    if a <= 0.01: return
    def f():
        pts = [(x - 165, y - 118), (x + 95, y - 118), (x + 95, y - 66), (x - 118, y - 66), (x - 118, y + 66),
               (x + 95, y + 66), (x + 95, y + 118), (x - 165, y + 118)]
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.close_path()
        cr.set_line_join(cairo.LINE_JOIN_ROUND)
        cr.save(); cr.translate(3, 4); cr.set_source_rgba(*SHADOW, 0.22); cr.fill_preserve(); cr.restore(); cr.new_path()
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.close_path()
        cr.set_source_rgba(*SLAB, 1); cr.fill_preserve()
        cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.stroke()
        for yy in np.linspace(y - 42, y + 42, 7):                # espiras da bobina
            cr.move_to(x - 174, yy); cr.line_to(x - 109, yy)
            cr.set_source_rgba(*COBRE, 1); cr.set_line_width(6); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    fade_group(cr, a, f)


# ------------------------------------------------------------------ p09. linhas que se dividem
class Campos:
    DUR = 25.0
    XS, XW, WW, HJ, HL = 470.0, 1260.0, 760.0, 116.0, 84.0
    YS = (230.0, 540.0, 850.0)
    T_IN = (0.3, 0.7, 1.1)                    # fontes e linhas aparecem
    T_AP = (3.2, 8.4, 13.6)                   # aparelho aparece
    D_AP, D_K = 1.0, 2.4                      # rampa do campo começa em T_AP + D_AP
    T_SINT = 19.2

    def __init__(self):
        na, cd = wl_rgb(589.0), wl_rgb(643.8)
        # (padrão, cor, px por unidade, deslocamento do centro da janela, aparelho)
        self.rows = [(STARK_D2, na, 210.0, -105.0, "E"), (CD, cd, 150.0, 0.0, "B"), (NA_D2, na, 110.0, 0.0, "B")]

    def k(self, t, i):
        k = smooth((t - self.T_AP[i] - self.D_AP) / self.D_K)
        return k

    def draw(self, cr, t):
        for i, (pad, col, sx, off, ap) in enumerate(self.rows):
            y = self.YS[i]
            a = smooth((t - self.T_IN[i]) / 0.8)
            k = self.k(t, i)
            kq = k * k if ap == "E" else k                      # Stark quadrático: deslocamento ∝ E²
            aa = smooth((t - self.T_AP[i]) / self.D_AP)
            # aparelho por trás da fonte
            (placas if ap == "E" else eletroima)(cr, self.XS, y, aa)
            linhas_campo(cr, self.XS - 12, y, smooth((t - self.T_AP[i] - self.D_AP) / 1.2), aa)
            fonte_luz(cr, self.XS - 12, y, t, a, seed=5 + i)
            # feixe até a janela
            x0, x1 = self.XS + 95, self.XW - self.WW / 2
            if a > 0.01: beam_glow(cr, ((x1, y - 16), (x1, y + 16)), ((x0, y - 8), (x0, y + 8)), col, 0.16 * a)
            # janela e linha
            xc = self.XW + off
            janela(cr, self.XW, y, self.WW, self.HJ, col, a)
            if k > 0.01:                                         # guia na posição sem campo
                dashed_line(cr, [(xc, y - self.HJ / 2 + 12), (xc, y + self.HJ / 2 - 12)], NAVY, 0.30 * k, 1.6, (3, 7))
            g = pulso(t, self.T_AP[i] + self.D_AP + self.D_K, 0.2, 1.2) + pulso(t, self.T_SINT, 0.2, 1.4)
            linhas(cr, xc, y, self.HL, pad, sx, kq, col, smooth((t - self.T_IN[i] - 0.3) / 0.6), 1.0 + 1.5 * g)
            ga = pulso(t, self.T_SINT, 0.2, 1.4)
            if ga > 0.01: brilho(cr, self.XS - 12, y, 90, col, 0.5 * ga)


# ------------------------------------------------------------------ p10. Zeeman segundo Sommerfeld: o ângulo da órbita
PHI = math.radians(18)                         # elevação da câmera (a órbita horizontal vira elipse)


def proj(cx, cy, p):
    """(x, y para cima, z para o observador) -> tela, câmera elevada de PHI."""
    x, y, z = p
    return cx + x, cy - (y * math.cos(PHI) - z * math.sin(PHI)), y * math.sin(PHI) + z * math.cos(PHI)


class InclinacaoB:
    """Órbita circular n = k = 2 (L = 2ħ) num campo B vertical. A órbita inclina (θ = ângulo entre L e B) e o nível
    de energia acompanha: ΔE = μB·B·(2 cos θ). Depois só valem projeções inteiras: m = 2 cos θ ∈ {2, 1, 0, −1, −2}
    (θ = 0°, 60°, 90°, 120°, 180°). A órbita trava no ângulo permitido mais próximo; os 5 estados aparecem um a um
    (crossfade, sem movimento) e cada um acende o seu subnível. Síntese: as 5 orientações e os 5 subníveis."""
    DUR = 28.0
    CX, CY, R, HB = 620.0, 560.0, 215.0, 86.0          # átomo; HB = px por ħ
    XN0, XN1, YN, S = 1220.0, 1700.0, 560.0, 66.0       # nível; S = px por μB·B
    T_AT, T_NV, T_B, D_B = 0.3, 0.9, 2.2, 1.8
    T_INC = (4.6, 8.4)                                  # inclinação contínua: 0 -> 150° -> 40°
    T_Q, T_LOCK = 12.4, 13.8
    T_M = (16.0, 18.0, 20.0, 22.0)                      # trocas: m = 2, 0, −1, −2
    T_FIM = 24.0
    ORDEM = [1, 2, 0, -1, -2]
    PER = 3.0

    def th_m(self, m): return math.acos(m / 2)

    def estado(self, t):
        """Devolve [(θ, peso)] (crossfade entre estados quantizados) e o m 'contínuo' do nível."""
        if t < self.T_LOCK:
            th = math.radians(150) * smooth((t - self.T_INC[0]) / 3.4) - math.radians(110) * smooth((t - self.T_INC[1]) / 3.4)
            th += (self.th_m(1) - math.radians(40)) * smooth((t - self.T_LOCK + 1.0) / 1.0)
            return [(th, 1.0)], 2 * math.cos(th)
        i = sum(1 for tm in self.T_M if t >= tm)
        cur = self.ORDEM[i]
        if i < len(self.T_M):
            pass
        c = smooth((t - self.T_M[i - 1]) / 0.6) if i > 0 else 1.0
        if i > 0 and c < 1:
            prev = self.ORDEM[i - 1]
            return [(self.th_m(prev), 1 - c), (self.th_m(cur), c)], None
        return [(self.th_m(cur), 1.0)], cur

    def orbita(self, cr, th, u_e, a, col):
        """Desenha a órbita (metade de trás mais fraca), o núcleo, o elétron e o vetor L para o ângulo th."""
        L = (math.sin(th), math.cos(th), 0.0)
        e1 = (math.cos(th), -math.sin(th), 0.0); e2 = (0.0, 0.0, 1.0)
        def pt(u):
            return proj(self.CX, self.CY, tuple(self.R * (math.cos(u) * e1[j] + math.sin(u) * e2[j]) for j in range(3)))
        us = np.linspace(0, 2 * math.pi, 241)
        P = [pt(u) for u in us]
        def metade(frente):
            segs, cur = [], []
            for x, y, z in P:
                if (z >= 0) == frente: cur.append((x, y))
                elif cur: segs.append(cur); cur = []
            if cur: segs.append(cur)
            return segs
        def tr(segs):
            for s in segs:
                cr.move_to(*s[0])
                for q in s[1:]: cr.line_to(*q)
        xe, ye, ze = pt(u_e)
        # trás
        traco_brilho(cr, lambda: tr(metade(False)), col, 0.40 * a, 3.5, 0.5)
        if ze < 0: electron(cr, xe, ye, 0.75 * a, 1.0)
        ion(cr, self.CX, self.CY, 17)
        # vetor L (2ħ) com ticks a cada ħ
        xL, yL, _ = proj(self.CX, self.CY, tuple(2 * self.HB * c for c in L))
        seta_brilho(cr, self.CX, self.CY, xL, yL, NAVY, a, 5.0, 20, 0.6)
        traco_brilho(cr, lambda: tr(metade(True)), col, 0.95 * a, 4.0, 1.0)
        if ze >= 0: electron(cr, xe, ye, a, 1.0)
        return xL, yL

    def draw(self, cr, t):
        aA = smooth((t - self.T_AT) / 1.0)
        kB = smooth((t - self.T_B) / self.D_B)
        col = COR_NIVEL[2]
        # campo B: linhas verticais dos lados, de baixo para cima
        for dx in (-420, -350, 350, 420):
            X = self.CX + dx; h = 300
            if kB <= 0: break
            cr.move_to(X, self.CY + h); cr.line_to(X, self.CY + h - 2 * h * kB)
            cr.set_source_rgba(*NAVY, 0.45); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            if kB > 0.55:
                ah = smooth((kB - 0.55) / 0.2)
                cr.move_to(X, self.CY - 9); cr.line_to(X - 7, self.CY + 7); cr.line_to(X + 7, self.CY + 7); cr.close_path()
                cr.set_source_rgba(*NAVY, 0.6 * ah); cr.fill()
        # eixo do campo pelo núcleo + marcas das projeções permitidas
        dashed_line(cr, [(self.CX, self.CY + 290), (self.CX, self.CY - 290)], NAVY, 0.30 * kB, 1.6, (3, 7))
        kq = smooth((t - self.T_Q) / 0.8)
        hq = self.HB * math.cos(PHI)
        for m in range(-2, 3):
            if kq > 0.01: tick(cr, self.CX, self.CY - m * hq, vertical=False, a=kq, size=11)
        # guias dos subníveis permitidos
        for m in range(-2, 3):
            if kq > 0.01:
                y = self.YN - self.S * m
                dashed_line(cr, [(self.XN0, y), (self.XN1, y)], NAVY, 0.6 * kq, 2.0, (3, 8))
        dashed_line(cr, [(self.XN0, self.YN), (self.XN1, self.YN)], NAVY, 0.35 * kB * (1 - kq), 1.6, (10, 9))
        # subníveis já visitados (ficam acesos)
        vis = [1] if t >= self.T_LOCK else []
        vis += [m for tm, m in zip(self.T_M, self.ORDEM[1:]) if t >= tm + 0.3]
        g_fim = pulso(t, self.T_FIM + 0.8, 0.2, 1.4)
        for m in vis:
            y = self.YN - self.S * m
            nivel(cr, self.XN0, self.XN1, y, col, 0.95, 4.5, 1.0 + 1.5 * g_fim)
        # o estado atual
        est, mc = self.estado(t)
        u_e = 2 * math.pi * t / self.PER
        if mc is not None and t < self.T_LOCK + 0.01:
            y = self.YN - self.S * mc * kB
            nivel(cr, self.XN0, self.XN1, y, col, aA * smooth((t - self.T_NV) / 0.8), 5.0, 1.0)
        # halo no subnível atual
        if t >= self.T_LOCK:
            for th, w in est:
                m = round(2 * math.cos(th)); y = self.YN - self.S * m
                halo_traco(cr, lambda y=y: (cr.move_to(self.XN0, y), cr.line_to(self.XN1, y)), col, 0.9 * w, 6.0)
        # síntese: as 5 orientações em fantasma
        kf = smooth((t - self.T_FIM) / 1.2)
        if kf > 0.01:
            for m in range(-2, 3):
                fade_group(cr, 0.22 * kf, lambda m=m: self.orbita(cr, self.th_m(m), u_e, 1.0, col))
        for th, w in est:
            def f(th=th):
                xL, yL = self.orbita(cr, th, u_e, 1.0, col)
                kp = smooth((t - self.T_Q) / 0.8)
                if kp > 0.01:                                # projeção de L no eixo do campo
                    dashed_line(cr, [(xL, yL), (self.CX, yL)], NAVY, 0.5 * kp, 1.6, (3, 7))
                    traco_brilho(cr, lambda: (cr.move_to(self.CX, self.CY), cr.line_to(self.CX, yL)), GOLD, kp, 3.5, 1.0)
                    cr.arc(self.CX, yL, 6, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, kp); cr.fill()
            fade_group(cr, aA * w, f)
        if t >= self.T_LOCK:
            p = pulso(t, self.T_LOCK, 0.15, 1.0)
            if p > 0.01: brilho(cr, self.CX, self.CY - hq, 34, GOLD, p)


# ------------------------------------------------------------------ p11. Stark segundo Sommerfeld/Epstein: a orientação da elipse
class InclinacaoE:
    """Elipse n = 2, k = 1 (e = √3/2) entre placas (campo E horizontal, para a direita). O elétron passa mais tempo
    no afélio: a posição média fica a (3/2)·e·a do núcleo, do lado do afélio (ponto dourado). A energia do elétron
    no campo é U = e·F·x̄: a órbita gira e o nível acompanha ∝ cos α. O círculo (k = 2) tem x̄ = 0: não se desloca.
    Quantização (Epstein 1916): projeção de e no campo = (n1 − n2)/n ∈ {−½, 0, ½} -> cos α = ±1/√3 ou 0.
    Os 3 estados aparecem um a um (crossfade) e acendem 3 subníveis (+, 0, −: ΔE = ±3 e a0 F e 0)."""
    DUR = 28.0
    CX, CY, A = 640.0, 560.0, 170.0
    XP = 350.0                                          # placas em CX ± XP
    XN0, XN1, YN, S = 1240.0, 1700.0, 560.0, 78.0
    E_ = math.sqrt(3) / 2
    PER = 3.2
    T_AT, T_NV, T_P, D_P = 0.3, 0.9, 2.2, 1.8
    T_MED = 4.6
    T_ROT = (6.8, 10.2)                                 # 90° -> 20° -> 160°
    T_CIRC = (13.4, 15.6)                               # vira círculo e volta
    T_Q, T_LOCK = 17.4, 18.8
    T_M = (20.6, 22.4)                                  # trocas para α0 e α−
    T_FIM = 24.4

    def __init__(self):
        self.al = {1: math.acos(1 / math.sqrt(3)), 0: math.pi / 2, -1: math.acos(-1 / math.sqrt(3))}
        self.ordem = [1, 0, -1]

    def xbar(self, alpha, e):
        return 1.5 * e * self.A * math.cos(alpha)

    def estado(self, t):
        """[(α, e, peso)] e o x̄ contínuo (px) para o nível."""
        if t < self.T_LOCK:
            al = math.pi / 2 - math.radians(70) * smooth((t - self.T_ROT[0]) / 3.0) \
                 + math.radians(140) * smooth((t - self.T_ROT[1]) / 3.0)
            al += (self.al[-1] - math.radians(160)) * smooth((t - self.T_LOCK + 1.0) / 1.0)
            c = smooth((t - self.T_CIRC[0]) / 0.6) * (1 - smooth((t - self.T_CIRC[1]) / 0.6))
            st = [(al, self.E_, 1 - c)] + ([(al, 0.0, c)] if c > 0.001 else [])
            return st, (1 - c) * self.xbar(al, self.E_)
        i = sum(1 for tm in self.T_M if t >= tm)
        orde = [-1, 0, 1]
        cur = orde[i]
        c = smooth((t - self.T_M[i - 1]) / 0.6) if i > 0 else 1.0
        if i > 0 and c < 1:
            return [(self.al[orde[i - 1]], self.E_, 1 - c), (self.al[cur], self.E_, c)], None
        return [(self.al[cur], self.E_, 1.0)], None

    def orbita(self, cr, alpha, e, tau, a, col, media=0.0):
        N = (self.CX, self.CY)
        b = self.A * math.sqrt(1 - e * e)
        phi = alpha + math.pi                          # perigeu oposto ao afélio
        elipse(cr, N, self.A, b, phi, col, a, 4.0, 1.0)
        ion(cr, *N, 17)
        M = 2 * math.pi * tau / self.PER
        Ee = float(kepler_E(M, e))
        xp, yp = self.A * (math.cos(Ee) - e), b * math.sin(Ee)
        x = xp * math.cos(phi) - yp * math.sin(phi); y = xp * math.sin(phi) + yp * math.cos(phi)
        if media > 0.01:                                # posição média do elétron (lado do afélio)
            d = 1.5 * e * self.A
            xm, ym = self.CX + d * math.cos(alpha), self.CY - d * math.sin(alpha)
            if d > 1:
                traco_brilho(cr, lambda: (cr.move_to(*N), cr.line_to(xm, ym)), GOLD, a * media, 3.5, 1.0)
            cr.arc(xm, ym, 7, 0, 2 * math.pi); cr.set_source_rgba(*GOLD, a * media); cr.fill()
        electron(cr, self.CX + x, self.CY - y, a, 1.0)

    def draw(self, cr, t):
        aA = smooth((t - self.T_AT) / 1.0)
        kP = smooth((t - self.T_P) / self.D_P)
        aP = smooth((t - self.T_P + 0.8) / 0.8)
        col = COR_NIVEL[2]
        # placas verticais e campo horizontal (da esquerda para a direita)
        def pl():
            for x in (self.CX - self.XP - 26, self.CX + self.XP):
                metal_slab(cr, x, self.CY - 290, 26, 580)
        fade_group(cr, aP, pl)
        if kP > 0:
            x0, x1 = self.CX - self.XP + 12, self.CX + self.XP - 12
            for dy in (-250, -170, 170, 250):
                y = self.CY + dy
                cr.move_to(x0, y); cr.line_to(x0 + (x1 - x0) * kP, y)
                cr.set_source_rgba(*NAVY, 0.45); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
                if kP > 0.55:
                    ah = smooth((kP - 0.55) / 0.2); xm = (x0 + x1) / 2
                    cr.move_to(xm + 9, y); cr.line_to(xm - 7, y - 7); cr.line_to(xm - 7, y + 7); cr.close_path()
                    cr.set_source_rgba(*NAVY, 0.6 * ah); cr.fill()
        # eixo do campo pelo núcleo e marcas das posições médias permitidas
        dashed_line(cr, [(self.CX - self.XP + 20, self.CY), (self.CX + self.XP - 20, self.CY)], NAVY, 0.30 * kP, 1.6, (3, 7))
        kq = smooth((t - self.T_Q) / 0.8)
        for m in (-1, 0, 1):
            if kq > 0.01: tick(cr, self.CX + m * self.xbar(self.al[1], self.E_), self.CY, vertical=True, a=kq, size=11)
        # nível(is)
        s_px = self.S / self.xbar(self.al[1], self.E_)    # px de energia por px de x̄
        for m in (-1, 0, 1):
            if kq > 0.01:
                y = self.YN - self.S * m
                dashed_line(cr, [(self.XN0, y), (self.XN1, y)], NAVY, 0.6 * kq, 2.0, (3, 8))
        dashed_line(cr, [(self.XN0, self.YN), (self.XN1, self.YN)], NAVY, 0.35 * kP * (1 - kq), 1.6, (10, 9))
        vis = [-1] if t >= self.T_LOCK else []
        vis += [m for tm, m in zip(self.T_M, (0, 1)) if t >= tm + 0.3]
        gf = pulso(t, self.T_FIM + 0.8, 0.2, 1.4)
        for m in vis:
            nivel(cr, self.XN0, self.XN1, self.YN - self.S * m, col, 0.95, 4.5, 1.0 + 1.5 * gf)
        est, xb = self.estado(t)
        if xb is not None:
            nivel(cr, self.XN0, self.XN1, self.YN - s_px * xb * kP, col, aA * smooth((t - self.T_NV) / 0.8), 5.0, 1.0)
        else:
            orde = {round(math.cos(al) * math.sqrt(3)): 0 for al, _, _ in est}
            for al, e, w in est:
                m = round(math.cos(al) * math.sqrt(3)); y = self.YN - self.S * m
                halo_traco(cr, lambda y=y: (cr.move_to(self.XN0, y), cr.line_to(self.XN1, y)), col, 0.9 * w, 6.0)
        # síntese: as 3 orientações em fantasma
        kf = smooth((t - self.T_FIM) / 1.2)
        med = smooth((t - self.T_MED) / 0.8)
        if kf > 0.01:
            for m in (-1, 0, 1):
                fade_group(cr, 0.22 * kf, lambda m=m: self.orbita(cr, self.al[m], self.E_, t, 1.0, col, 1.0))
        for al, e, w in est:
            fade_group(cr, aA * w, lambda al=al, e=e: self.orbita(cr, al, e, t, 1.0, col, med))
        p = pulso(t, self.T_MED + 0.4, 0.15, 1.0)
        if p > 0.01 and est:
            al = est[0][0]; d = 1.5 * self.E_ * self.A
            brilho(cr, self.CX + d * math.cos(al), self.CY - d * math.sin(al), 34, GOLD, p)


# ------------------------------------------------------------------ p10 com rótulos (pedido do Eudão): estilo.tipo, cinza
def vet(cr, eq, x, y, a=1.0, ha="c"):
    """Rótulo de vetor: a letra (itálico) com uma setinha por cima."""
    if a <= 0.01: return
    eq.draw(cr, x, y, ha, a)
    w = eq.w; xc = x - {"c": 0, "l": -w / 2, "r": w / 2}[ha]
    yt = y - 0.62 * eq.tam
    cr.set_source_rgba(*CINZA_EQ, a); cr.set_line_width(2.6); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(xc - 0.42 * w - 2, yt); cr.line_to(xc + 0.42 * w + 4, yt); cr.stroke()
    cr.move_to(xc + 0.42 * w + 8, yt); cr.line_to(xc + 0.42 * w - 2, yt - 5.5); cr.line_to(xc + 0.42 * w - 2, yt + 5.5)
    cr.close_path(); cr.fill()


class InclinacaoBRotulos(InclinacaoB):
    """A p10 com rótulos: L (ponta do vetor), B (campo), θ (arco entre B e L), mħ (projeção), eixo E com
    "B = 0" na referência e m = 2 … −2 nos subníveis. Mesmos tempos da p10."""
    TAM = 52

    def __init__(self):
        r = lambda s, it=True: Equacao(T(s, it=it), self.TAM)
        self.L, self.B, self.th, self.E = r("L"), r("B"), r("θ"), r("E")
        self.mh = Equacao(Seq(T("m"), T("ħ")), 46)
        self.b0 = Equacao(Seq(T("B"), Esp(0.25), T("=", it=False), Esp(0.25), T("0")), 40)
        self.ms = {m: Equacao(Seq(T("m"), Esp(0.25), T("=", it=False), Esp(0.25),
                                  T(("−" if m < 0 else "") + str(abs(m)))), 40) for m in range(-2, 3)}

    def draw(self, cr, t):
        super().draw(cr, t)
        aA = smooth((t - self.T_AT) / 1.0)
        kB = smooth((t - self.T_B) / self.D_B)
        kq = smooth((t - self.T_Q) / 0.8)
        est, _ = self.estado(t)
        # campo B: no alto, entre as duas linhas da direita
        vet(cr, self.B, self.CX + 385, self.CY - 335, smooth((t - self.T_B - 1.0) / 0.7))
        for th, w in est:
            L = (math.sin(th), math.cos(th), 0.0)
            xL, yL, _ = proj(self.CX, self.CY, tuple(2 * self.HB * c for c in L))
            dx, dy = xL - self.CX, yL - self.CY; d = math.hypot(dx, dy) or 1
            vet(cr, self.L, xL + 30 * dx / d + 30, yL + 30 * dy / d + 8, aA * w * smooth((t - 1.0) / 0.7))
            # θ: arco do eixo (para cima) até L, na tela
            ka = w * smooth((t - self.T_INC[0] - 0.6) / 0.7) * min(1.0, th / math.radians(14))
            if ka > 0.01:
                ang = math.atan2(dy, dx); r0 = 62
                cr.new_path(); cr.arc(self.CX, self.CY, r0, -math.pi / 2, ang) if ang > -math.pi / 2 else \
                    cr.arc_negative(self.CX, self.CY, r0, -math.pi / 2, ang)
                cr.set_source_rgba(*CINZA_EQ, 0.8 * ka); cr.set_line_width(2.2); cr.stroke()
                mid = (-math.pi / 2 + ang) / 2
                self.th.draw(cr, self.CX + 98 * math.cos(mid), self.CY + 98 * math.sin(mid) + 4, "c", ka)
            # projeção mħ, à esquerda do eixo
            if kq > 0.01 and abs(yL - self.CY) > 20:
                self.mh.draw(cr, self.CX - 30, yL, "r", kq * w)
        # diagrama: eixo E e rótulos
        xe = self.XN0 - 60
        ae = smooth((t - self.T_NV) / 0.8)
        if ae > 0.01:
            arrow(cr, xe, self.YN + 200, xe, self.YN - 210, CINZA_EQ, ae, 3.0, 14)
            self.E.draw(cr, xe, self.YN - 250, "c", ae)
        self.b0.draw(cr, self.XN1 + 22, self.YN, "l", kB * (1 - kq))
        vis = [1] if t >= self.T_LOCK else []
        vis += [m for tm, m in zip(self.T_M, self.ORDEM[1:]) if t >= tm + 0.3]
        for m in vis:
            tm = self.T_LOCK if m == 1 else self.T_M[self.ORDEM.index(m) - 1] + 0.3
            k = smooth((t - tm) / 0.6)
            self.ms[m].draw(cr, self.XN1 + 22, self.YN - self.S * m + 10 * (1 - k), "l", k)


MODOS = {"campos": Campos, "inclinacao_B": InclinacaoB, "inclinacao_B_rotulos": InclinacaoBRotulos, "inclinacao_E": InclinacaoE}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
