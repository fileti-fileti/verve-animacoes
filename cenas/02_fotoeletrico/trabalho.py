"""Work function animation: energy well (left) feeding a live K-vs-nu plot (right); two metals.
Physical scales: h = 4.1357e-15 eV s. Metal A: W = 1.9 eV; metal B: W = 2.6 eV.
python3 trabalho.py out.mp4 [--frames t1,...]
"""
import sys, os, math, subprocess
import numpy as np
import cairo

W_, H, FPS, DUR = 1920, 1080, 30, 34.0
NF = int(DUR * FPS)
NAVY = (0x14 / 255, 0x39 / 255, 0x5b / 255)
STEEL = (0x4c / 255, 0x8f / 255, 0xb0 / 255)
FILL_A = (0xea / 255, 0xf0 / 255, 0xf5 / 255)
FILL_B = (0xf3 / 255, 0xee / 255, 0xe4 / 255)
H_EV = 4.1357e-15
SC = 180                      # px per eV (same in diagram and plot)
EVAC = 430                    # vacuum level y == K = 0 axis
WA, WB = 1.9, 2.6
R_E = 9.5
DIRP = np.array([math.cos(math.radians(70)), math.sin(math.radians(70))])
NRM = np.array([-DIRP[1], DIRP[0]])
PK_L, PK_A, C_PH, PATH = 150, 17, 820, 470

# diagram geometry
MX0, XS, XR = 150, 420, 900
XE = XS - 56                  # active electron
BOX_H = 118
# plot geometry
PX0, PX1 = 1030, 1870
NU_MAX = 8.0                  # in 1e14 Hz
def px_nu(nu): return PX0 + (PX1 - PX0 - 30) * nu / NU_MAX
def py_K(K): return EVAC - K * SC

NU_A = [4.0, 4.4, 4.8, 5.2, 5.6, 6.0, 6.5, 7.0, 7.5]
NU_B = [5.6, 6.0, 6.4, 6.7, 7.0, 7.3, 7.5]
T_A0, T_B0, DT = 1.0, 19.0, 1.3
EV_A = [(T_A0 + DT * k, nu, 0) for k, nu in enumerate(NU_A)]
EV_B = [(T_B0 + DT * k, nu, 1) for k, nu in enumerate(NU_B)]
EVENTS = EV_A + EV_B
T_RISE, T_HOLD = 0.45, 0.30
LINE_A = (12.6, 14.2, 15.4)   # solid start, dashed start, dashed end
LINE_B = (28.0, 29.6, 30.8)
MORPH = (17.0, 18.6)


def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def lerp(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(len(a)))


def wl_rgb(lam):
    """Visible wavelength (nm) -> RGB, darkened for a white background."""
    if lam < 440: r, g, b = -(lam - 440) / 60, 0, 1
    elif lam < 490: r, g, b = 0, (lam - 440) / 50, 1
    elif lam < 510: r, g, b = 0, 1, -(lam - 510) / 20
    elif lam < 580: r, g, b = (lam - 510) / 70, 1, 0
    elif lam < 645: r, g, b = 1, -(lam - 645) / 65, 0
    else: r, g, b = 1, 0, 0
    f = 0.55 + 0.45 * (lam - 380) / 40 if lam < 420 else (0.55 + 0.45 * (780 - lam) / 80 if lam > 700 else 1)
    g *= 1 - 0.25 * math.exp(-((lam - 575) / 28) ** 2)      # push yellows toward amber, not olive
    c = np.array([r, g, b]) * f
    lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    if lum > 0.58: c *= 0.58 / lum
    return tuple(np.clip(c * 0.92 + 0.02, 0, 1))


def lam_nm(nu): return 2.998e17 / (nu * 1e14)


def K_of(nu, W): return H_EV * nu * 1e14 - W


class Scene:
    def __init__(self):
        rng = np.random.default_rng(5)
        self.sea = [(rng.uniform(MX0 + 18, XS - 18), rng.uniform(20, BOX_H - 16), rng.uniform(0, 6.3), rng.uniform(0, 6.3))
                    for _ in range(20)]
        self.sea = [p for p in self.sea if not (abs(p[0] - XE) < 26 and p[1] < 36)]
        self.top = [(x, rng.uniform(0, 6.3)) for x in np.linspace(MX0 + 22, XS - 22, 6) if abs(x - XE) > 30]

    # ------------------------------------------------ helpers
    @staticmethod
    def dot(cr, x, y, a=1.0, s=1.0, col=NAVY):
        cr.arc(x, y, R_E * s, 0, 2 * math.pi); cr.set_source_rgba(*col, a); cr.fill_preserve()
        cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(2); cr.stroke()

    @staticmethod
    def arrow(cr, x0, y0, x1, y1, col, a, lw=3.5, head=14):
        if a <= 0.01: return
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 2: return
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        cr.set_source_rgba(*col, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.move_to(x0, y0); cr.line_to(x1 - ux * head * 0.6, y1 - uy * head * 0.6); cr.stroke()
        cr.move_to(x1, y1); cr.line_to(x1 - ux * head - uy * 7, y1 - uy * head + ux * 7)
        cr.line_to(x1 - ux * head + uy * 7, y1 - uy * head - ux * 7); cr.close_path(); cr.fill()

    def packet(self, cr, c, col, lam_px, a):
        u = np.linspace(-PK_L / 2, PK_L / 2, 180)
        y = PK_A * np.exp(-(u / (PK_L * 0.26)) ** 2) * np.cos(2 * np.pi * u / lam_px)
        pts = c + u[:, None] * DIRP + y[:, None] * NRM
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.set_source_rgba(*col, a); cr.set_line_width(4.6)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

    # ------------------------------------------------ state
    def metal(self, t):
        k = smooth((t - MORPH[0]) / (MORPH[1] - MORPH[0]))
        W = WA + (WB - WA) * k
        return W, EVAC + W * SC, lerp(FILL_A, FILL_B, k)

    # ------------------------------------------------ diagram
    def draw_diagram(self, cr, t):
        W, EF, fill = self.metal(t)
        cr.new_sub_path()
        r = 14; x, y, w, h = MX0, EF, XS - MX0, BOX_H
        cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()
        cr.set_source_rgba(*fill, 1); cr.fill_preserve(); cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.stroke()
        for x, y, a, b in self.sea:
            self.dot(cr, x + 4 * math.sin(1.7 * t + a), EF + y + 3 * math.sin(2.2 * t + b))
        for x, a in self.top:
            self.dot(cr, x + 3 * math.sin(2.0 * t + a), EF + 1.5 * math.sin(2.6 * t + a))
        # barrier wall + vacuum level
        cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.set_line_join(cairo.LINE_JOIN_ROUND)
        cr.move_to(XS, EF + 14); cr.line_to(XS, EVAC); cr.line_to(XR, EVAC); cr.stroke()
        cr.set_dash([10, 9]); cr.set_line_width(2); cr.set_source_rgba(*NAVY, 0.45)
        cr.move_to(MX0 - 50, EVAC); cr.line_to(XS, EVAC); cr.stroke(); cr.set_dash([])
        # work-function bracket
        bx = MX0 - 38
        cr.set_source_rgba(*NAVY, 0.85); cr.set_line_width(3)
        cr.move_to(bx, EF - 4); cr.line_to(bx, EVAC + 4); cr.stroke()
        for yy, d in ((EF, 1), (EVAC, -1)):
            cr.move_to(bx, yy); cr.line_to(bx - 7, yy + d * 13); cr.line_to(bx + 7, yy + d * 13); cr.close_path(); cr.fill()
            cr.move_to(bx - 12, yy); cr.line_to(bx + 12, yy); cr.stroke()

    def draw_events(self, cr, t):
        W, EF, _ = self.metal(t)
        ax = XE - 26
        active_seen = False
        # incoming photon
        for te, nu, m in EVENTS:
            dt = te - t
            if 0 < dt < PATH / C_PH:
                col = wl_rgb(lam_nm(nu)); lam_px = 46 * lam_nm(nu) / 700
                c = np.array([XE, EF - 6]) - DIRP * C_PH * dt
                cr.save(); cr.rectangle(0, 0, 960, EF - 4); cr.clip()
                self.packet(cr, c, col, lam_px, smooth((1 - dt / (PATH / C_PH)) / 0.3)); cr.restore()
        # most recent event drives the active electron; earlier escapees keep flying
        past = [e for e in EVENTS if e[0] <= t]
        for idx, (te, nu, m) in enumerate(past):
            a = t - te
            Wm = WA if m == 0 else WB
            EFm = EVAC + Wm * SC
            col = wl_rgb(lam_nm(nu))
            E = H_EV * nu * 1e14
            K = E - Wm
            hgt = E * SC
            is_last = idx == len(past) - 1
            if a < 0.45:
                k = a / 0.45
                cr.arc(XE, EFm, 8 + 36 * k, 0, 2 * math.pi)
                cr.set_source_rgba(*col, 0.55 * (1 - k)); cr.set_line_width(3.5 * (1 - k) + 0.5); cr.stroke()
            rise = smooth(a / T_RISE)
            y_now = EFm - hgt * rise
            if K <= 0:
                fall = smooth((a - T_RISE - T_HOLD) / 0.5)
                fade = 1 - smooth((a - T_RISE - T_HOLD - 0.3) / 0.6)
                self.arrow(cr, ax, EFm, ax, EFm - hgt * rise, col, fade)
                if is_last:
                    self.dot(cr, XE, EFm - hgt * rise * (1 - fall)); active_seen = True
                continue
            t_go = T_RISE + T_HOLD
            fade = 1 - smooth((a - t_go - 0.6) / 0.8)
            if fade > 0.01:
                self.arrow(cr, ax, EFm, ax, y_now, col, fade)
                if y_now < EVAC:
                    cr.rectangle(ax - 12, y_now + 8, 24, EVAC - y_now - 8)
                    cr.set_source_rgba(*col, 0.22 * fade); cr.fill()
                # guide to the plot point
                g = smooth((a - t_go) / 0.25) * fade
                if g > 0.01 and a >= t_go:
                    cr.set_dash([3, 7]); cr.set_line_width(2); cr.set_source_rgba(*col, 0.55 * g)
                    cr.move_to(ax + 14, y_now); cr.line_to(px_nu(nu) - 14, y_now); cr.stroke(); cr.set_dash([])
            ytop = EFm - hgt
            if a < t_go:
                if is_last: self.dot(cr, XE, y_now); active_seen = True
            else:
                v = 380 * math.sqrt(K / 0.86)
                x = XE + v * (a - t_go)
                al = 1 - smooth((x - 780) / 100)
                if al > 0.01:
                    tail = x - v * min(a - t_go, 0.24)
                    gr = cairo.LinearGradient(tail, ytop, x, ytop)
                    gr.add_color_stop_rgba(0, *NAVY, 0); gr.add_color_stop_rgba(1, *NAVY, 0.45 * al)
                    cr.move_to(tail, ytop); cr.line_to(x, ytop); cr.set_source(gr)
                    cr.set_line_width(2 * R_E * 0.8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
                    self.dot(cr, x, ytop, al)
                if is_last:
                    reg = smooth((a - t_go - 0.6) / 0.6)
                    if reg > 0: self.dot(cr, XE, EF, reg, 0.6 + 0.4 * reg)
                    active_seen = True
        if not active_seen:
            self.dot(cr, XE, EF)

    # ------------------------------------------------ plot
    def draw_axes(cr):
        cr.set_source_rgba(*NAVY, 1); cr.set_line_width(3.5)
        Scene.arrow(cr, PX0 - 20, EVAC, PX1 + 10, EVAC, NAVY, 1, 3.5, 18)
        Scene.arrow(cr, PX0, EVAC + WB * SC + 40, PX0, py_K(1.45), NAVY, 1, 3.5, 18)

    def draw_plot(self, cr, t):
        Scene.draw_axes(cr)
        dimA = 1 - 0.55 * smooth((t - MORPH[0]) / (MORPH[1] - MORPH[0]))
        for (lines, W, lcol, dim) in ((LINE_A, WA, NAVY, dimA), (LINE_B, WB, STEEL, 1.0)):
            s0, d0, d1 = lines
            nu0 = W / H_EV / 1e14
            # solid fit line nu0 -> NU_MAX
            k = smooth((t - s0) / (d0 - s0))
            if k > 0:
                nu_end = nu0 + (7.9 - nu0) * k
                cr.set_source_rgba(*lcol, 0.9 * dim); cr.set_line_width(4); cr.set_line_cap(cairo.LINE_CAP_ROUND)
                cr.move_to(px_nu(nu0), EVAC); cr.line_to(px_nu(nu_end), py_K(K_of(nu_end, W))); cr.stroke()
                # threshold tick
                cr.set_line_width(3); cr.move_to(px_nu(nu0), EVAC - 10 * k); cr.line_to(px_nu(nu0), EVAC + 10 * k); cr.stroke()
            # dashed extrapolation back to nu = 0 (intercept -W)
            k2 = smooth((t - d0) / (d1 - d0))
            if k2 > 0:
                nu_end = nu0 * (1 - k2)
                cr.set_dash([12, 10]); cr.set_source_rgba(*lcol, 0.75 * dim); cr.set_line_width(3)
                cr.move_to(px_nu(nu0), EVAC); cr.line_to(px_nu(nu_end), py_K(K_of(nu_end, W))); cr.stroke(); cr.set_dash([])
            # intercept marker + guide back to the metal's Fermi level
            k3 = smooth((t - d1) / 0.9)
            if k3 > 0:
                yI = EVAC + W * SC
                cr.arc(PX0, yI, 7, 0, 2 * math.pi); cr.set_source_rgba(*lcol, k3 * dim); cr.fill()
                vis = k3 * dim * (1 if lines is LINE_B or t < MORPH[0] else 1 - smooth((t - MORPH[0]) / 0.6))
                if vis > 0.01:
                    cr.set_dash([3, 8]); cr.set_line_width(2); cr.set_source_rgba(*lcol, 0.5 * vis)
                    cr.move_to(XS + 14, yI); cr.line_to(XS + 14 + (PX0 - 14 - XS - 14) * k3, yI); cr.stroke(); cr.set_dash([])
        # data points
        for te, nu, m in EVENTS:
            Wm = WA if m == 0 else WB
            K = K_of(nu, Wm)
            col = wl_rgb(lam_nm(nu))
            dim = dimA if m == 0 else 1.0
            ta = te + (T_RISE + T_HOLD if K > 0 else T_RISE + T_HOLD + 0.5)
            a = t - ta
            if a < 0: continue
            x = px_nu(nu); y = py_K(max(K, 0))
            pop = smooth(a / 0.25)
            if a < 0.5:
                k = a / 0.5
                cr.arc(x, y, 10 + 22 * k, 0, 2 * math.pi)
                cr.set_source_rgba(*col, 0.5 * (1 - k)); cr.set_line_width(2.5); cr.stroke()
            if K > 0:
                cr.arc(x, y, 9.5 * pop, 0, 2 * math.pi); cr.set_source_rgba(*col, dim); cr.fill_preserve()
                cr.set_source_rgba(1, 1, 1, dim); cr.set_line_width(2); cr.stroke()
            else:
                cr.arc(x, y, 7.5 * pop, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, dim); cr.fill_preserve()
                cr.set_source_rgba(*col, dim); cr.set_line_width(3); cr.stroke()

    def draw(self, cr, t):
        self.draw_diagram(cr, t)
        self.draw_plot(cr, t)
        self.draw_events(cr, t)


Scene.draw_axes = staticmethod(Scene.draw_axes)


def render(out, stills=None):
    sc = Scene()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H)
    cr = cairo.Context(surf); cr.set_antialias(cairo.ANTIALIAS_BEST)
    proc = None
    if stills is None:
        tmp = out[:-4] + ".part.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                                 "-s", f"{W_}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16",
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
    st = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
    render(sys.argv[1], st)
