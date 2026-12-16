"""Compton scattering — three matched animations (same style as the photoelectric set).
Exact relativistic Compton kinematics in units of lambda_C (Compton wavelength) and m_e c:
  lam' = lam + (1 - cos th);  p = 1/lam;  p_e = p_in - p_out;  K_e = 1/lam - 1/lam';  v_e/c = |p_e| / (1 + K_e)
Incident lam0 = 2 lambda_C (~4.9 pm, ~255 keV hard X-ray) so that the shift is visible.
python3 compton.py setup|colisao|angulos out.mp4 [--frames t1,...]
"""
import sys, os, math, subprocess
import numpy as np
import cairo

W, H, FPS = 1920, 1080, 30
NAVY = (0x14 / 255, 0x39 / 255, 0x5b / 255)
XRAY = (0x5b / 255, 0x3f / 255, 0xc4 / 255)
SLAB = (0xea / 255, 0xf0 / 255, 0xf5 / 255)
ION_F = (0xbc / 255, 0xdc / 255, 0xec / 255)
ION_E = (0x4c / 255, 0x8f / 255, 0xb0 / 255)
SHADOW = (0x8f / 255, 0xa6 / 255, 0xb6 / 255)
LAM0 = 2.0
R_E = 9.5


def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def compton(th):
    """th: scattering angle (rad, + = counter-clockwise on screen). Returns lam1, electron angle, electron v/c, |p_e|."""
    lam1 = LAM0 + (1 - math.cos(th))
    pin = np.array([1 / LAM0, 0.0])
    pout = np.array([math.cos(th), math.sin(th)]) / lam1
    pe = pin - pout
    K = 1 / LAM0 - 1 / lam1
    return lam1, math.atan2(pe[1], pe[0]), np.linalg.norm(pe) / (1 + K), pe, pout, pin


def scr(v):  # math (y up) -> screen (y down)
    return np.array([v[0], -v[1]])


# ---------------------------------------------------------------- drawing helpers
def dot(cr, x, y, a=1.0, s=1.0, col=NAVY):
    cr.arc(x, y, R_E * s, 0, 2 * math.pi); cr.set_source_rgba(*col, a); cr.fill_preserve()
    cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(2 * min(s, 1.5)); cr.stroke()


def ion(cr, x, y, r=21):
    cr.arc(x + 2, y + 3, r, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22); cr.fill()
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*ION_F, 1); cr.fill_preserve()
    cr.set_source_rgba(*ION_E, 1); cr.set_line_width(2.4); cr.stroke()


def packet(cr, c, d, lam_px, a, L=150, A=17, lw=4.6, col=XRAY):
    if a <= 0.01: return
    d = np.asarray(d, float); n = np.array([-d[1], d[0]])
    u = np.linspace(-L / 2, L / 2, 220)
    y = A * np.exp(-(u / (L * 0.26)) ** 2) * np.cos(2 * np.pi * u / lam_px)
    pts = c + u[:, None] * d + y[:, None] * n
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*col, a); cr.set_line_width(lw)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()


def flash(cr, x, y, a, col=XRAY, rmax=38, dur=0.45):
    if 0 <= a < dur:
        k = a / dur
        cr.arc(x, y, 8 + rmax * k, 0, 2 * math.pi)
        cr.set_source_rgba(*col, 0.55 * (1 - k)); cr.set_line_width(3.5 * (1 - k) + 0.5); cr.stroke()


def flying_e(cr, p0, v, a, alpha, s=1.0):
    p = p0 + v * a
    tail = p - v * min(a, 0.24)
    g = cairo.LinearGradient(*tail, *p)
    g.add_color_stop_rgba(0, *NAVY, 0); g.add_color_stop_rgba(1, *NAVY, 0.45 * alpha)
    cr.move_to(*tail); cr.line_to(*p); cr.set_source(g)
    cr.set_line_width(2 * R_E * 0.8 * s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    dot(cr, *p, alpha, s)


def arrow(cr, x0, y0, x1, y1, col, a, lw=4.0, head=16):
    if a <= 0.01: return
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 2: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    cr.set_source_rgba(*col, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x0, y0); cr.line_to(x1 - ux * head * 0.6, y1 - uy * head * 0.6); cr.stroke()
    cr.move_to(x1, y1); cr.line_to(x1 - ux * head - uy * 8, y1 - uy * head + ux * 8)
    cr.line_to(x1 - ux * head + uy * 8, y1 - uy * head - ux * 8); cr.close_path(); cr.fill()


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


# ================================================================ 1. setup
class Setup:
    DUR = 16.0
    BX0, BX1, BY0, BY1 = 800, 1140, 290, 790
    YC, HALF = 540, 125
    C = 720

    def __init__(self):
        rng = np.random.default_rng(7)
        self.ions = [(x, y) for x in (870, 970, 1070) for y in (360, 470, 580, 690)]
        self.ions = [(x + rng.uniform(-14, 14), y + rng.uniform(-14, 14)) for x, y in self.ions]
        el = []
        while len(el) < 24:
            p = (rng.uniform(self.BX0 + 30, self.BX1 - 30), rng.uniform(self.BY0 + 30, self.BY1 - 30))
            if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 34 for q in self.ions + [e[:2] for e in el]):
                el.append((p[0], p[1], rng.uniform(0, 6.3), rng.uniform(0, 6.3)))
        self.el = el
        self.events = []      # (t_spawn, y, kind, idx, th)
        free = np.zeros(len(el))
        t = 0.3
        while t < self.DUR:
            y = self.YC + rng.uniform(-self.HALF + 15, self.HALF - 15)
            cand = [i for i, e in enumerate(el) if abs(e[1] - self.YC) < self.HALF - 12 and free[i] < t]
            if cand and rng.uniform() < 0.6:
                i = int(rng.choice(cand))
                th = math.radians(rng.uniform(25, 170)) * rng.choice([-1, 1])
                ts = t
                thit = ts + (el[i][0] + 100) / self.C
                free[i] = thit + 2.2
                self.events.append((ts, el[i][1], "hit", i, th, thit))
            else:
                self.events.append((t, y, "pass", -1, 0, 0))
            t += rng.uniform(0.18, 0.42)

    def epos(self, i, t):
        x, y, a, b = self.el[i]
        return np.array([x + 6 * math.sin(1.6 * t + a), y + 5 * math.sin(2.1 * t + b)])

    def draw(self, cr, t):
        # beam glow (incident) and faint transmitted beam
        g = cairo.LinearGradient(0, 0, self.BX0, 0)
        g.add_color_stop_rgba(0, *XRAY, 0.0); g.add_color_stop_rgba(0.35, *XRAY, 0.10); g.add_color_stop_rgba(1, *XRAY, 0.14)
        cr.rectangle(0, self.YC - self.HALF, self.BX0, 2 * self.HALF); cr.set_source(g); cr.fill()
        g = cairo.LinearGradient(self.BX1, 0, W, 0)
        g.add_color_stop_rgba(0, *XRAY, 0.11); g.add_color_stop_rgba(1, *XRAY, 0.0)
        cr.rectangle(self.BX1, self.YC - self.HALF, W - self.BX1, 2 * self.HALF); cr.set_source(g); cr.fill()
        # sample block
        rrect(cr, self.BX0, self.BY0, self.BX1 - self.BX0, self.BY1 - self.BY0, 18)
        cr.set_source_rgba(*SLAB, 1); cr.fill_preserve(); cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.stroke()
        for x, y in self.ions: ion(cr, x, y)
        state = {}
        for ev in self.events:
            if ev[2] == "hit" and ev[5] <= t: state[ev[3]] = ev
        for i in range(len(self.el)):
            if i not in state: dot(cr, *self.epos(i, t)); continue
            ev = state[i]; a = t - ev[5]
            lam1, phi, vc, *_ = compton(ev[4])
            v = self.C * vc * np.array([math.cos(phi), -math.sin(phi)])
            al = 1 - smooth((a - 0.5) / 0.9)
            if al > 0.01: flying_e(cr, self.epos(i, ev[5]), v, a, al)
            reg = smooth((a - 1.4) / 0.6)
            if reg > 0: dot(cr, *self.epos(i, t), reg, 0.6 + 0.4 * reg)
        # photons
        cr.save(); cr.rectangle(0, 0, W, H); cr.clip()
        for ts, y, kind, i, th, thit in self.events:
            a = t - ts
            if a < 0: continue
            if kind == "pass":
                x = -100 + self.C * a
                if x > W + 100: continue
                packet(cr, np.array([x, y]), (1, 0), 13 * LAM0, smooth((x + 100) / 200) * (1 - smooth((x - W + 160) / 160)))
            else:
                if t < thit:
                    x = -100 + self.C * a
                    packet(cr, np.array([x, y]), (1, 0), 13 * LAM0, smooth((x + 100) / 200))
                else:
                    b = t - thit
                    lam1, *_ = compton(th)
                    d = np.array([math.cos(th), -math.sin(th)])
                    p0 = np.array([self.el[i][0], y]) + 0
                    c = p0 + d * self.C * b
                    al = 1 - smooth((b - 0.9) / 0.6)
                    if al > 0.01: packet(cr, c, d, 13 * lam1, al)
                    flash(cr, *p0, b)
        cr.restore()


# ================================================================ 2. single collision + momentum triangle
class Colisao:
    DUR = 15.0
    CX, CY = 820, 560
    C = 400
    TH = math.radians(120)
    T_HIT = 2.6
    SP = 900            # px per (m_e c) for momentum arrows
    S = 1.9             # close-up scale

    def __init__(self):
        self.lam1, self.phi, self.vc, self.pe, self.pout, self.pin = compton(self.TH)
        self.dph = np.array([math.cos(self.TH), -math.sin(self.TH)])
        self.de = np.array([math.cos(self.phi), -math.sin(self.phi)])

    def draw(self, cr, t):
        c0 = np.array([self.CX, self.CY])
        lamp = 13 * self.S
        Lp, Ap, lw = 150 * self.S * 0.85, 17 * self.S * 0.85, 5.6
        a = t - self.T_HIT
        # faint trajectory traces after the collision
        tr = smooth((a - 0.2) / 0.6) * (1 - 0.5 * smooth((t - 6.2) / 0.8))
        if tr > 0:
            cr.set_dash([10, 10]); cr.set_line_width(2)
            cr.set_source_rgba(*XRAY, 0.35 * tr)
            cr.move_to(0, self.CY); cr.line_to(*c0); cr.stroke()
            cr.set_source_rgba(*NAVY, 0.25 * tr)
            cr.move_to(*c0); cr.line_to(*(c0 + np.array([520, 0]))); cr.stroke()           # forward reference
            cr.set_source_rgba(*XRAY, 0.35 * tr)
            cr.move_to(*c0); cr.line_to(*(c0 + self.dph * 700)); cr.stroke()
            cr.set_source_rgba(*NAVY, 0.35 * tr)
            cr.move_to(*c0); cr.line_to(*(c0 + self.de * 900)); cr.stroke()
            cr.set_dash([])
            # scattering angle arc (photon) and recoil arc (electron)
            k = smooth((a - 0.9) / 0.8) * (1 - smooth((t - 6.2) / 0.8))
            if k > 0:
                cr.set_line_width(3); cr.set_source_rgba(*XRAY, 0.8 * k)
                cr.arc_negative(self.CX, self.CY, 95, 0, -self.TH * k); cr.stroke()
                cr.set_source_rgba(*NAVY, 0.7 * k)
                cr.arc(self.CX, self.CY, 135, 0, -self.phi * k); cr.stroke()
        # incoming photon
        if a < 0:
            x = self.CX + self.C * a
            packet(cr, np.array([x, self.CY]), (1, 0), lamp * LAM0, smooth((x + 150) / 250), Lp, Ap, lw)
            dot(cr, self.CX, self.CY, 1, self.S)
        else:
            flash(cr, self.CX, self.CY, a, XRAY, 70, 0.6)
            # scattered photon (longer wavelength) and recoiling electron
            al = 1 - smooth((a - 2.4) / 0.7)
            packet(cr, c0 + self.dph * self.C * a, self.dph, lamp * self.lam1, al, Lp, Ap, lw)
            ve = self.C * self.vc
            ae = 1 - smooth((a - 2.6) / 0.7)
            if ae > 0.01: flying_e(cr, c0, self.de * ve, a, ae, self.S)
        # momentum vectors: p (incident), p' (scattered), p_e (electron) -> closed triangle p = p' + p_e
        k = smooth((t - 6.8) / 1.2)
        if k > 0:
            pin = scr(self.pin) * self.SP; pout = scr(self.pout) * self.SP; pe = scr(self.pe) * self.SP
            m = smooth((t - 9.2) / 1.8)                     # slide p_e to the tip of p'
            o_e = c0 + pout * m
            arrow(cr, *(c0), *(c0 + pin * k), XRAY, 0.9, 5, 20)
            arrow(cr, *(c0), *(c0 + pout * k), XRAY, 0.55, 5, 20)
            arrow(cr, *(o_e), *(o_e + pe * k), NAVY, 0.9, 5, 20)
            f = smooth((t - 11.2) / 0.8)
            if f > 0:
                cr.move_to(*c0); cr.line_to(*(c0 + pout)); cr.line_to(*(c0 + pin)); cr.close_path()
                cr.set_source_rgba(*XRAY, 0.07 * f); cr.fill()
                cr.arc(*(c0 + pin), 9 * f, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.9 * f); cr.fill()
            cr.arc(self.CX, self.CY, 6, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, k); cr.fill()


# ================================================================ 3. angle sweep + Δλ(θ) curve
class Angulos:
    DUR = 25.0
    CX, CY, R = 520, 610, 330
    C = 760
    ANG = [0, 30, 60, 90, 120, 150, 180]
    T0, DT = 0.8, 2.45
    PX0, PY0, PXS, PYS = 1090, 820, 4.0, 200     # plot origin, px/deg, px/lambda_C
    CURVE = (19.0, 21.2)

    def __init__(self):
        self.ev = []
        for k, deg in enumerate(self.ANG):
            ts = self.T0 + k * self.DT
            self.ev.append((ts, math.radians(deg), ts + (self.CX + 100) / self.C))

    def plot_pt(self, deg):
        return self.PX0 + self.PXS * deg, self.PY0 - self.PYS * (1 - math.cos(math.radians(deg)))

    def draw(self, cr, t):
        c0 = np.array([self.CX, self.CY])
        # detector ring (upper half) + forward reference
        cr.set_dash([6, 10]); cr.set_line_width(2); cr.set_source_rgba(*NAVY, 0.28)
        cr.arc_negative(self.CX, self.CY, self.R, 0, -math.pi); cr.stroke()
        cr.move_to(self.CX - self.R - 40, self.CY); cr.line_to(self.CX + self.R + 40, self.CY); cr.stroke(); cr.set_dash([])
        # axes
        arrow(cr, self.PX0 - 20, self.PY0, self.PX0 + 180 * self.PXS + 60, self.PY0, NAVY, 1, 3.5, 18)
        arrow(cr, self.PX0, self.PY0 + 20, self.PX0, self.PY0 - 2.35 * self.PYS, NAVY, 1, 3.5, 18)
        for deg in (90, 180):
            x = self.PX0 + self.PXS * deg
            cr.set_source_rgba(*NAVY, 1); cr.set_line_width(3); cr.move_to(x, self.PY0 - 9); cr.line_to(x, self.PY0 + 9); cr.stroke()
        for kk in (1, 2):
            y = self.PY0 - kk * self.PYS
            cr.move_to(self.PX0 - 9, y); cr.line_to(self.PX0 + 9, y); cr.stroke()
        # theory curve Δλ = λ_C (1 - cos θ)
        k = smooth((t - self.CURVE[0]) / (self.CURVE[1] - self.CURVE[0]))
        if k > 0:
            ds = np.linspace(0, 180 * k, 200)
            cr.set_source_rgba(*NAVY, 0.9); cr.set_line_width(4); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.move_to(*self.plot_pt(0))
            for d in ds[1:]: cr.line_to(*self.plot_pt(d))
            cr.stroke()
        # target electron (replaced after each recoil)
        last = [e for e in self.ev if e[2] <= t]
        if not last:
            dot(cr, *c0, 1, 1.3)
        else:
            ts, th, thit = last[-1]; a = t - thit
            if th == 0:
                dot(cr, *c0, 1, 1.3)
            else:
                reg = smooth((a - 0.9) / 0.6)
                if reg > 0: dot(cr, *c0, reg, 1.3 * (0.6 + 0.4 * reg))
        for ts, th, thit in self.ev:
            a = t - thit
            lam1, phi, vc, *_ = compton(th)
            # incoming photon
            if t >= ts and a < 0:
                x = -100 + self.C * (t - ts)
                packet(cr, np.array([x, self.CY]), (1, 0), 13 * LAM0, smooth((x + 100) / 200))
            if a < 0: continue
            if th > 0:
                flash(cr, *c0, a)
                ve = self.C * vc * np.array([math.cos(phi), -math.sin(phi)])
                al = 1 - smooth((a - 0.5) / 0.7)
                if al > 0.01: flying_e(cr, c0, ve, a, al, 1.3)
            # scattered photon travels to the ring and stays there
            d = np.array([math.cos(th), -math.sin(th)])
            r = min(self.C * a, self.R)
            packet(cr, c0 + d * r, d, 13 * lam1, 1.0)
            # data point
            if r >= self.R:
                b = a - self.R / self.C
                x, y = self.plot_pt(math.degrees(th))
                pop = smooth(b / 0.25)
                flash(cr, x, y, b, XRAY, 26, 0.5)
                cr.arc(x, y, 9.5 * pop, 0, 2 * math.pi); cr.set_source_rgba(*XRAY, 1); cr.fill_preserve()
                cr.set_source_rgba(1, 1, 1, 1); cr.set_line_width(2); cr.stroke()


# ================================================================ 4. classical wave vs photons (split screen)
class OndaParticula:
    DUR = 16.0
    C = 300
    LAMPX = 26           # px per lambda_C (close-up scale: incident 52 px)
    PW = 960
    EX, EY = 540, 540    # electron position inside each panel

    def __init__(self):
        rng = np.random.default_rng(11)
        self.ev = []     # right panel: (t_spawn, th, t_hit)
        t = 0.4
        while t < self.DUR:
            th = math.radians(rng.uniform(35, 165)) * rng.choice([-1, 1])
            self.ev.append((t, th, t + (self.EX + 120) / self.C))
            t += rng.uniform(1.7, 2.2)

    def left(self, cr, t):
        lam = self.LAMPX * LAM0
        ex = self.EX
        front = -20 + self.C * t                     # leading edge of the continuous wave
        # incident continuous wave (passes through, slightly weakened after the electron)
        xend = min(front, self.PW + 10)
        xs = np.arange(0, xend, 2.0)
        if len(xs) > 2:
            ys = self.EY + 22 * np.sin(2 * np.pi * (xs - self.C * t) / lam)
            cr.move_to(xs[0], ys[0])
            for x, y in zip(xs[1:], ys[1:]): cr.line_to(x, y)
            span = max(front, 1.0)
            g = cairo.LinearGradient(0, 0, span, 0)
            def stop(x, a): g.add_color_stop_rgba(min(max(x / span, 0), 1), *XRAY, a)
            stop(0, 0); stop(110, 1)
            if front > ex + 10: stop(ex - 10, 1); stop(ex + 30, 0.5)
            stop(max(front - 70, 111), 1 if front <= ex + 10 else 0.5); stop(front, 0)
            cr.set_source(g); cr.set_line_width(4.6); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
        # driven electron oscillates in place and re-radiates circular wavefronts with the SAME wavelength
        t_on = (ex + 20) / self.C
        drive = smooth((t - t_on) / 0.8)
        ey = self.EY + 9 * drive * math.sin(2 * np.pi * (ex - self.C * t) / lam)
        if t > t_on:
            Rmax = 560
            n0 = 0
            while True:
                r = self.C * (t - t_on) - n0 * lam
                if r < 0: break
                if r < Rmax:
                    al = 0.55 * (1 - r / Rmax) * smooth(r / 40)
                    cr.arc(ex, self.EY, r, 0, 2 * math.pi)
                    cr.set_source_rgba(*XRAY, al); cr.set_line_width(2.6); cr.stroke()
                n0 += 1
        dot(cr, ex, ey, 1, 1.5)

    def right(self, cr, t):
        c0 = np.array([self.EX, self.EY])
        L, A = 200, 22
        last = [e for e in self.ev if e[2] <= t]
        if not last:
            dot(cr, *c0, 1, 1.5)
        else:
            reg = smooth((t - last[-1][2] - 0.9) / 0.6)
            if reg > 0: dot(cr, *c0, reg, 1.5 * (0.6 + 0.4 * reg))
        for ts, th, thit in self.ev:
            a = t - thit
            if t < ts: continue
            if a < 0:
                x = -120 + self.C * (t - ts)
                packet(cr, np.array([x, self.EY]), (1, 0), self.LAMPX * LAM0, smooth((x - 70) / 160), L, A)
                continue
            lam1, phi, vc, *_ = compton(th)
            flash(cr, *c0, a, XRAY, 50, 0.55)
            d = np.array([math.cos(th), -math.sin(th)])
            al = 1 - smooth((a - 1.6) / 0.6)
            if al > 0.01: packet(cr, c0 + d * self.C * a, d, self.LAMPX * lam1, al, L, A)
            ve = self.C * vc * np.array([math.cos(phi), -math.sin(phi)])
            ae = 1 - smooth((a - 1.3) / 0.6)
            if ae > 0.01: flying_e(cr, c0, ve, a, ae, 1.5)

    def draw(self, cr, t):
        for k, fn in enumerate((self.left, self.right)):
            cr.save(); cr.rectangle(k * self.PW, 0, self.PW, H); cr.clip()
            cr.translate(k * self.PW, 0); fn(cr, t); cr.restore()
        # thin divider
        cr.set_source_rgba(*NAVY, 0.15); cr.set_line_width(2)
        cr.move_to(self.PW, 140); cr.line_to(self.PW, H - 140); cr.stroke()


# ================================================================ render
def render(mode, out, stills=None):
    sc = {"setup": Setup, "colisao": Colisao, "angulos": Angulos, "onda_particula": OndaParticula}[mode]()
    NF = int(sc.DUR * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(surf); cr.set_antialias(cairo.ANTIALIAS_BEST)
    proc = None
    if stills is None:
        tmp = out[:-4] + ".part.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16",
                                 "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp],
                                stdin=subprocess.PIPE)
        frames = range(NF)
    else:
        frames = [round(s * FPS) for s in stills]
    for f in frames:
        t = f / FPS
        cr.set_source_rgb(1, 1, 1); cr.paint()
        sc.draw(cr, t)
        surf.flush()
        if proc: proc.stdin.write(bytes(surf.get_data()))
        else: surf.write_to_png(f"{out}_{f:04d}.png")
    if proc:
        proc.stdin.close()
        if proc.wait() == 0: os.replace(tmp, out)


if __name__ == "__main__":
    st = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
    render(sys.argv[1], sys.argv[2], st)
