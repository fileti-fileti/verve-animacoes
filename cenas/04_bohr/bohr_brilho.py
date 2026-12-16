"""Modelo de Bohr — cenas 1 a 6 (incluindo a 5a) refeitas no estilo com brilho das cenas 7 e 8.

Mesma geometria e mesmos tempos de bohr.py (as âncoras de docs/ROTEIROS.md continuam valendo); só muda o visual:
- órbitas estacionárias sólidas, com halo, na cor do número quântico (COR_NIVEL), como nas cenas 7 e 8;
- órbita clássica (não estacionária) continua pontilhada: sólido colorido = estado estacionário;
- emissão clássica: frentes com halo e o elétron brilhando em teal enquanto irradia (intensidade ~ potência, comprimida);
  o choque com o núcleo vira um estouro;
- setas (aceleração, L) e marcas douradas com brilho; pontos do gráfico r x L na cor de cada n.
O elétron e o núcleo ficam como nas cenas 7 e 8 (sem halo permanente).

Uso (da raiz do repo):
    .venv/bin/python cenas/04_bohr/bohr_brilho.py colapso renders/04_bohr/bohr_1_colapso_brilho.mp4
    .venv/bin/python cenas/04_bohr/bohr_brilho.py colapso previews/bb_colapso --frames 3,9
"""
import sys, math
import numpy as np
import cairo
from estilo import *
import bohr as B
from bohr import fade_group, painel, divisor, C_FR, halo_orbita, pulso


# ------------------------------------------------------------------ utilidades com brilho
def frentes_brilho(cr, cx, cy, t, nasc, C, rmax, col=TEAL):
    """Frentes de emissão (mesma lei de estilo.frentes) com halo suave em cada anel."""
    for te, r0, s in nasc:
        if t < te: continue
        r = r0 + C * (t - te)
        if r > rmax: continue
        al = (0.38 + 0.5 * s) * (1 - ((r - r0) / (rmax - r0)) ** 1.5) * smooth((r - r0) / 30)
        if al <= 0.005: continue
        lw = 2.8 + 1.8 * s
        for w_, k in ((lw * 4.0, 0.10), (lw * 2.2, 0.22), (lw, 1.0)):
            cr.new_sub_path(); cr.arc(cx, cy, r, 0, 2 * math.pi)
            cr.set_source_rgba(*col, al * k); cr.set_line_width(w_); cr.stroke()


def seta_acel_b(cr, x, y, cx, cy, r, a):
    """Aceleração centrípeta com brilho (dourada, do elétron para o núcleo)."""
    L = min(64.0, r - R_ION - R_E - 14)
    a *= smooth((L - 18) / 14)
    if a <= 0.01: return
    ux, uy = (cx - x) / r, (cy - y) / r
    x0, y0 = x + ux * (R_E + 4), y + uy * (R_E + 4)
    seta_brilho(cr, x0, y0, x0 + ux * L, y0 + uy * L, GOLD, a, 4.0, 17, 1.0)


def reaparece(cr, x, y, age, col):
    """Elétron reaparece numa órbita sem fóton: brilho suave na cor da órbita (nada de estouro)."""
    if 0 <= age < 0.7: brilho(cr, x, y, 20 + 22 * smooth(age / 0.7), col, 0.7 * (1 - smooth(age / 0.7)))


# ------------------------------------------------------------------ átomos
class AtomoClassicoB(B.AtomoClassico):
    """Rutherford com brilho: frentes com halo, elétron acende em teal enquanto irradia, estouro no núcleo."""

    def draw(self, cr, t, seta_a=0.0, orb_a=0.42):
        cx, cy = self.cx, self.cy
        frentes_brilho(cr, cx, cy, t, self.nasc, C_FR, self.rmax)
        orbita(cr, cx, cy, self.r0, orb_a * (1 - 0.55 * smooth((t - self.t_on) / 3)))
        tr = self.theta_rel(t)
        if tr > 0:
            pts = [self.xy(u) for u in np.append(np.arange(0, tr, 0.04), tr)]
            trajetoria(cr, pts, 0.16, 1.6)
        ion(cr, cx, cy)
        dt = t - self.t_end
        if dt < 0:
            span = min(tr - self.theta_rel(t - 0.24), 1.5)
            rastro_curvo(cr, [self.xy(u) for u in np.linspace(tr - span, tr, 14)])
            x, y = self.xy(tr)
            if t > self.t_on:                       # brilha enquanto irradia; mais forte quanto menor o raio
                s = min(1.0, math.log(self.r0 / self.r_of(tr)) / math.log(4))
                brilho(cr, x, y, 26 + 24 * s, TEAL, smooth((t - self.t_on) / 0.6) * (0.55 + 0.9 * s))
            seta_acel_b(cr, x, y, cx, cy, self.r_of(tr), seta_a)
            electron(cr, x, y)
        else:
            if dt < 1.0:
                brilho(cr, cx, cy, 40 + 110 * smooth(dt / 1.0), TEAL, 1.7 * (1 - smooth(dt / 1.0)))
                estouro(cr, cx, cy, dt, TEAL, 0.7, 95, 12)
                flash(cr, cx, cy, dt, TEAL, 64, 0.6)
                flash(cr, cx, cy, dt - 0.15, NAVY, 48, 0.55)
            k = smooth(dt / 0.18)
            if k < 1:
                x, y = self.xy(self.th_end)
                electron(cr, x, y, 1 - k, 1 - 0.6 * k)


class AtomoBohrB(B.AtomoBohr):
    """Órbita que não irradia. m = 0: pontilhada (igual à clássica); m = 1: estacionária sólida com brilho."""

    def draw(self, cr, t, seta_a=0.0, m=1.0, col=COR_NIVEL[2], nucleo=True, orbitas=True):
        if orbitas:
            orbita(cr, self.cx, self.cy, self.r, 0.42 * (1 - m))
            orbita_estacionaria(cr, self.cx, self.cy, self.r, col, 0.95 * m, 4.0)
        if nucleo: ion(cr, self.cx, self.cy)
        rastro_curvo(cr, [self.xy(u) for u in np.linspace(t - 0.24, t, 14)])
        x, y = self.xy(t)
        seta_acel_b(cr, x, y, self.cx, self.cy, self.r, seta_a)
        electron(cr, x, y)


# ------------------------------------------------------------------ 1. colapso clássico
class Colapso(B.Colapso):
    def __init__(self):
        self.a = AtomoClassicoB(960, 540, 330, 1.5, self.T_ON, 8.0, 1050)


# ------------------------------------------------------------------ 2. 1º postulado: não irradia
class SemRadiacao(B.SemRadiacao):
    """Igual à versão simples até T_ON; quando a esquerda começa a irradiar, a órbita da direita
    vira estacionária (pontilhada -> sólida com brilho, com um pulso de halo)."""
    MORPH = 1.2

    def __init__(self):
        self.cl = AtomoClassicoB(480, 540, self.R0, self.T0, self.T_ON, 8.0, 720)
        self.bo = AtomoBohrB(1440, 540, self.R0, self.T0)

    def draw(self, cr, t):
        m = smooth((t - self.T_ON) / self.MORPH)
        def dir_():
            halo_orbita(cr, 1440, 540, self.R0, COR_NIVEL[2], pulso(t, self.T_ON + self.MORPH, 0.4, 1.2))
            self.bo.draw(cr, t, sa, m)
        def f():
            painel(cr, 0, lambda: self.cl.draw(cr, t, sa * (1 - smooth((t - self.cl.t_end + 0.6) / 0.4))))
            painel(cr, 960, dir_)
            divisor(cr)
        sa = smooth((t - self.T_SETA) / 1.0)
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 3. órbitas permitidas
class OrbitasPermitidas(B.OrbitasPermitidas):
    """Morfismo 7–8,6 s: o contínuo some e as permitidas n = 1, 2, 3 se desenham, sólidas e coloridas,
    uma após a outra (0,2 s de defasagem), cada uma com um pulso de halo ao fechar."""
    SWEEP, STAG = 1.2, 0.2

    def draw(self, cr, t):
        def f():
            m = smooth((t - self.T_MORPH) / 1.6)
            cin = smooth((t - 1.0) / 1.0) * (1 - m)
            for r in self.cont:
                if r in self.RN: continue
                orbita(cr, self.CX, self.CY, r, 0.13 * cin, 1.4, None)
            for i, r in enumerate(self.RN):
                n = i + 1
                orbita(cr, self.CX, self.CY, r, 0.13 * cin, 1.4, None)
                t0 = self.T_MORPH + self.STAG * i
                fr = smooth((t - t0) / self.SWEEP)
                orbita_estacionaria(cr, self.CX, self.CY, r, COR_NIVEL[n], 0.95, 4.0, 1.0, fr)
                halo_orbita(cr, self.CX, self.CY, r, COR_NIVEL[n], pulso(t, t0 + self.SWEEP, 0.15, 1.0))
            ion(cr, self.CX, self.CY)
            rastro_curvo(cr, [self.xy(max(u, 0)) for u in np.linspace(t - 0.24, t, 14)])
            electron(cr, *self.xy(t))
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 4. síntese: estabilidade
class Estabilidade(B.Estabilidade):
    def __init__(self):
        self.cl = AtomoClassicoB(480, 540, self.RN[1], self.T0, self.T_ON, 7.0, 640)
        self.bo = AtomoBohrB(1440, 540, self.RN[1], self.T0)

    def draw(self, cr, t):
        def esq(): self.cl.draw(cr, t, 0.0)
        def dir_():
            for n, r in enumerate(self.RN, 1): orbita_estacionaria(cr, 1440, 540, r, COR_NIVEL[n], 0.95, 4.0)
            self.bo.draw(cr, t, 0.0, orbitas=False)
        def f(): painel(cr, 0, esq); painel(cr, 960, dir_); divisor(cr)
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 5. órbitas estacionárias
class OrbitasEstacionarias(B.OrbitasEstacionarias):
    """Contínuo fino + estacionárias sólidas coloridas (o mesmo visual em que a cena 7 termina o morfismo,
    mas aqui o contínuo fica). O elétron some e reaparece com um brilho suave na cor da órbita (sem fóton)."""

    def draw(self, cr, t):
        def f():
            for r in self.cont: orbita(cr, self.CX, self.CY, r, 0.13, 1.4, None)
            for n, r in self.RN.items(): orbita_estacionaria(cr, self.CX, self.CY, r, COR_NIVEL[n], 0.95, 4.0)
            ion(cr, self.CX, self.CY)
            for i, (n, t0, t1) in enumerate(self.SLOTS):
                if not (t0 <= t <= t1): continue
                fin = 1.0 if i == 0 else smooth((t - t0) / self.FO)
                fout = 1 - smooth((t - (t1 - self.FO)) / self.FO)
                a, s = fin * fout, 0.6 + 0.4 * fin
                r = self.RN[n]; w = 2 * math.pi / (self.T2 * (r / 168.0) ** 1.5)
                th = math.pi / 2 + 2.3 * i + w * (t - t0)
                xy = lambda u: (self.CX + r * math.cos(u), self.CY - r * math.sin(u))
                if i > 0: reaparece(cr, *xy(th), t - t0, COR_NIVEL[n])
                span = min(0.24 * w, 1.5, w * (t - t0))
                rastro_curvo(cr, [xy(u) for u in np.linspace(th - span, th, 14)], a, s)
                electron(cr, *xy(th), a, s)
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 5a. argumento circular
class ArgumentoCircular(B.ArgumentoCircular):
    """Continua do quadro final da 5 com brilho. Marcas e arco dourados com halo; pulso com brilho dourado."""
    E = OrbitasEstacionarias

    def draw(self, cr, t):
        dim = 1 - 0.55 * smooth(t / 1.0)
        for r in self.E().cont: orbita(cr, self.CX, self.CY, r, 0.13 * dim, 1.4, None)
        for n, r in self.E.RN.items():
            orbita_estacionaria(cr, self.CX, self.CY, r, COR_NIVEL[n], 0.95 * (1 if n == 2 else dim), 4.0)
        ion(cr, self.CX, self.CY)
        th = self.th0 + self.W * t
        km = smooth((t - 1.0) / 0.8)
        ka = smooth((t - 2.0) / 0.8)
        head = th - 0.13
        for mk in self.MARCAS:
            age = ((head - mk) % (2 * math.pi)) / self.W if t > 2.8 else 99
            pul = 1 - smooth(age / 0.5) if age < 0.5 else 0.0
            x0, y0 = self.xy(mk, self.R - 18 - 5 * pul); x1, y1 = self.xy(mk, self.R + 18 + 5 * pul)
            if pul > 0: brilho(cr, *self.xy(mk), 34 + 26 * pul, GOLD, 1.4 * pul)
            traco_brilho(cr, lambda: (cr.move_to(x0, y0), cr.line_to(x1, y1)), GOLD, km, 5 + 3 * pul, 1.0 + pul)
            if age < 0.5: flash(cr, *self.xy(mk), age, GOLD, 34, 0.5)
        if ka > 0.01:
            L = self.ARC * ka
            us = np.linspace(head - L, head, 60)
            pts = [self.xy(u) for u in us]
            # halo ao longo do arco (mais forte perto da ponta)
            for j0, al in ((30, 0.5), (0, 0.35)):
                sub = pts[j0:]
                halo_traco(cr, lambda sub=sub: [cr.move_to(*sub[0])] + [cr.line_to(*p) for p in sub[1:]], GOLD, ka * al, 6)
            cr.set_line_cap(cairo.LINE_CAP_BUTT)
            for i in range(len(pts) - 2):
                cr.move_to(*pts[i]); cr.line_to(*pts[i + 1])
                cr.set_source_rgba(*GOLD, ka * (i + 1) / len(pts)); cr.set_line_width(6); cr.stroke()
            seta_curva(cr, pts[-6:], GOLD, ka, 6, 20)
        if ka < 0.99:
            span = min(0.24 * self.W, 1.5)
            rastro_curvo(cr, [self.xy(u) for u in np.linspace(th - span, th, 14)], 1 - ka)
        electron(cr, *self.xy(th))


# ------------------------------------------------------------------ 6. momento angular
class MomentoAngular(B.MomentoAngular):
    """Fase clássica: órbita pontilhada (raio contínuo), vetor L navy com brilho, curva r ∝ L² navy com brilho.
    Quantização: órbitas n = 1, 2, 3 sólidas em perspectiva (COR_NIVEL), a ocupada mais forte; vetor L, pontos
    e guias na cor do n ocupado."""

    def vetor_L(self, cr, L, a, ticks, col=NAVY):
        if a <= 0.01: return
        x, y0 = self.CX, self.CY - R_ION - 2
        seta_brilho(cr, x, y0, x, y0 - L * self.U, col, a, 5, 22, 1.0)
        for k in range(1, int(round(L))):
            tick(cr, x, y0 - k * self.U, False, a * ticks, 11)

    def draw(self, cr, t):
        m = smooth((t - self.T_MORPH) / 1.6)
        w = self.pesos(t)

        def atomo():
            if m < 1:
                orbita(cr, self.CX, self.CY, self.rs[self.idx(t)], 0.42 * (1 - m), k=self.K)
            for n in (1, 2, 3):
                orbita_estacionaria(cr, self.CX, self.CY, self.R1 * n * n, COR_NIVEL[n],
                                    m * (0.35 + 0.6 * w[n]), 3.0 + 1.0 * w[n], 1.0, 1.0, self.K)
            est = []
            if m < 1 or t < self.SEQ[0][1]:
                ti = self.idx(t)
                est.append((self.rs[ti] if t < self.T_MORPH else self.R1 * 4, self.th[ti], self.Lc(t), 1.0, m,
                            lerp(NAVY, COR_NIVEL[2], m)))
            else:
                for n in (1, 2, 3):
                    if w[n] > 0.01:
                        r = self.R1 * n * n
                        Tn = self.T_REF * (r / self.R_REF) ** 1.5
                        th = self.th[self.idx(self.T_MORPH)] + 2 * math.pi * (t - self.T_MORPH) / Tn
                        est.append((r, th, float(n), w[n], 1.0, COR_NIVEL[n]))
            for r, th, L, a, tk, c in est: self.eletron(cr, r, th, a, 0, t, False)
            ion(cr, self.CX, self.CY)
            for r, th, L, a, tk, c in est: self.vetor_L(cr, L, a, tk, c)
            for r, th, L, a, tk, c in est: self.eletron(cr, r, th, a, 0, t, True)

        def grafico():
            eixos(cr, self.GX0, self.GY0, 3.4 * self.GX + 20, 10.2 * self.GY + 10)
            for n in (1, 2, 3):
                tick(cr, *self.gp(n, 0), True, m)
                tick(cr, *self.gp(0, n * n), False, m)
            lo, hi = self.Lvis[self.idx(min(t, self.T_MORPH))]
            if t > 1.0 and m < 1:
                pts = [self.gp(L, L * L) for L in np.linspace(lo, hi, 120)]
                traco_brilho(cr, lambda: [cr.move_to(*pts[0])] + [cr.line_to(*p) for p in pts[1:]], NAVY, 1 - m, 4.0)
            if m > 0:
                curva(cr, [self.gp(L, L * L) for L in np.linspace(0, 3.2, 160)], 0.45 * m, 3.0, (12, 10))
            if t < self.T_MORPH + 0.8:
                L = self.Lc(min(t, self.T_MORPH)); x, y = self.gp(L, L * L)
                a = 1 - smooth((t - self.T_MORPH) / 0.8)
                curva(cr, [(x, y), (x, self.GY0)], 0.5 * a, 2, (3, 8))
                curva(cr, [(x, y), (self.GX0, y)], 0.5 * a, 2, (3, 8))
                brilho(cr, x, y, 30, NAVY, 0.5 * a)
                ponto(cr, x, y, a, 1.2)
            for n in (1, 2, 3):
                x, y = self.gp(n, n * n)
                b = t - (self.T_MORPH + 0.6 + 0.3 * n)
                pop = smooth(b / 0.25)
                if pop <= 0: continue
                c = COR_NIVEL[n]
                if 0 <= b < 0.6: brilho(cr, x, y, 30 + 20 * smooth(b / 0.6), c, 1.2 * (1 - smooth(b / 0.6)))
                flash(cr, x, y, b, c, 26, 0.5)
                if t > self.SEQ[0][1] and w[n] > 0.01:
                    curva(cr, [(x, y), (x, self.GY0)], 0.6 * w[n], 2.4, (3, 8), c)
                    curva(cr, [(x, y), (self.GX0, y)], 0.6 * w[n], 2.4, (3, 8), c)
                    brilho(cr, x, y, 34, c, 0.8 * w[n])
                ponto(cr, x, y, pop, 1.0 + 0.35 * w[n], c)

        def f(): atomo(); grafico()
        fade_group(cr, smooth(t / 0.8), f)


# ------------------------------------------------------------------ 6 com rótulos (exceção à regra "sem texto", pedida pelo Eudão)
FONTE = "Avenir Next"


def rotulo(cr, x, y, runs, size, a=1.0, ha="c", col=NAVY):
    """Texto em Avenir Next centrado verticalmente em y. runs: [(texto, itálico, subscrito)].
    O subscrito é desenhado à mão (a fonte não tem '₀'): 62% do tamanho, rebaixado 0,28 size."""
    if a <= 0.01: return
    def fonte(it, sub):
        cr.select_font_face(FONTE, cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        cr.set_font_size(size * (0.62 if sub else 1.0))
    wtot = 0.0
    for s, it, sub in runs: fonte(it, sub); wtot += cr.text_extents(s).x_advance
    x0 = x - {"c": wtot / 2, "r": wtot, "l": 0}[ha]
    yb = y + 0.36 * size                                  # linha de base (altura de maiúscula ~0,72 size)
    cr.set_source_rgba(*col, a)
    for s, it, sub in runs:
        fonte(it, sub); cr.move_to(x0, yb + (0.28 * size if sub else 0)); cr.show_text(s)
        x0 += cr.text_extents(s).x_advance


class MomentoAngularRotulos(MomentoAngular):
    """Cena 6 com brilho + rótulos dos eixos (L, r) e dos ticks (ħ, 2ħ, 3ħ; a₀, 4a₀, 9a₀)."""
    S_EIXO, S_TICK = 46, 34

    def draw(self, cr, t):
        super().draw(cr, t)
        ae = smooth(t / 0.8)
        m = smooth((t - self.T_MORPH) / 1.6)
        xe = self.GX0 + 3.4 * self.GX + 20; ye = self.GY0 - (10.2 * self.GY + 10)
        rotulo(cr, xe + 34, self.GY0, [("L", True, False)], self.S_EIXO, ae)
        rotulo(cr, self.GX0, ye - 36, [("r", True, False)], self.S_EIXO, ae)
        for n in (1, 2, 3):
            c = "" if n == 1 else str(n)
            x, _ = self.gp(n, 0)
            rotulo(cr, x, self.GY0 + 44, [(c, False, False), ("ħ", True, False)], self.S_TICK, m)
            _, y = self.gp(0, n * n)
            rotulo(cr, self.GX0 - 26, y, [(str(n * n) if n > 1 else "", False, False), ("a", True, False),
                                         ("0", False, True)], self.S_TICK, m, "r")


# ------------------------------------------------------------------ 7 (variante). transições, abrindo do quadro final da 5 com brilho
class Transicoes(B.Transicoes):
    """Igual a bohr.py transicoes, mas o primeiro quadro é o último da 5 com brilho: órbitas já sólidas e
    coloridas desde o início; no morfismo (0,3–1,5 s) só o contínuo fino some."""

    def __init__(self):
        super().__init__()
        n, thr, tr, t0, t1, fi, fo = self.el.segs[0]      # rastro completo já no quadro 0 (emenda com a 5)
        self.el.segs[0] = (n, thr, tr, t0 - 1.0, t1, fi, fo)

    def draw(self, cr, t):
        m = smooth((t - self.MORPH[0]) / (self.MORPH[1] - self.MORPH[0]))
        for r in self.E().cont: orbita(cr, self.CX, self.CY, r, 0.13 * (1 - m), 1.4, None)
        pc, J = self.col, self.J
        for n, r in self.RN.items(): orbita_estacionaria(cr, self.CX, self.CY, r, COR_NIVEL[n], 0.95, 4.0)
        halo_orbita(cr, self.CX, self.CY, self.RN[2], pc, pulso(t, self.t_abs, 0.5, 0.5))
        halo_orbita(cr, self.CX, self.CY, self.RN[3], pc, pulso(t, self.t_abs + J, 0.1, 1.2))
        halo_orbita(cr, self.CX, self.CY, self.RN[3], pc, pulso(t, self.t_em, 0.6, 0.6))
        halo_orbita(cr, self.CX, self.CY, self.RN[2], pc, pulso(t, self.t_em + J, 0.1, 1.2))
        ion(cr, self.CX, self.CY)
        B.foton_chega(cr, self.p_abs, (1, 0), t, self.t_abs, pc, self.lam, self.p_abs[0] + 100)
        B.fx_implosao(cr, self.p_abs, t, self.t_abs, pc, self.th_abs)
        B.fx_chegada(cr, self.p_abs3, t, self.t_abs + J, pc)
        for n, th, a, s, age in self.el.estados(t):
            if n == 3: B.fx_antecipa(cr, self.el.xy(3, th), t, self.t_em, pc)
        B.fx_estouro(cr, self.p_em, t, self.t_em, pc, self.th_em)
        B.foton_sai(cr, self.p_em, self.d_em, t, self.t_em, pc, self.lam, 900)
        B.fx_chegada(cr, self.p_em2, t, self.t_em + J, pc)
        self.el.draw(cr, t)


MODOS = {"colapso": Colapso, "sem_radiacao": SemRadiacao,
         "orbitas_permitidas": OrbitasPermitidas, "estabilidade": Estabilidade,
         "estacionarias": OrbitasEstacionarias, "argumento_circular": ArgumentoCircular,
         "momento_angular": MomentoAngular, "momento_angular_rotulos": MomentoAngularRotulos,
         "transicoes": Transicoes}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
