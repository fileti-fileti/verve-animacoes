"""Energy-diagram view of the photoelectric effect: red / yellow / blue photons on the same metal.
Energies (eV): W = 1.9 (cesium-like); red 700 nm = 1.77, yellow 580 nm = 2.14, blue 450 nm = 2.76.
python3 energia.py out.mp4 [--frames t1,...]
"""
import sys, os, math, subprocess
import numpy as np
import cairo
from foto import (rgb, rrect, smooth, NAVY, SLAB_FILL, RED, YEL, BLU, R_E, PK_L, PK_A, DIRP, NRM)

W_, H, FPS, DUR = 1920, 1080, 30, 16.0
NF = int(DUR * FPS)
SC = 255                  # px per eV
EF = 850                  # Fermi level (y)
WF = 1.9                  # work function (eV)
EVAC = EF - WF * SC
BOT = 990
C_PH = 820
PATH = 520
V_BLUE = 380              # px/s for K = 0.86 eV; v ∝ sqrt(K)

CASES = [(RED, 46, 1.77), (YEL, 33, 2.14), (BLU, 24, 2.76)]
EVENTS = [0.9 + 3.1 * k for k in range(5)]
T_RISE, T_HOLD = 0.45, 0.35


class Col:
    def __init__(self, x0, w, col, lam, E, seed):
        self.x0, self.w, self.col, self.lam, self.E = x0, w, col, lam, E
        self.mx0, self.xs, self.xr = x0 + 95, x0 + 330, x0 + w - 20
        self.xe = self.xs - 52                      # active electron
        self.K = E - WF
        self.v = V_BLUE * math.sqrt(self.K / (2.76 - WF)) if self.K > 0 else 0
        rng = np.random.default_rng(seed)
        self.sea = [(rng.uniform(self.mx0 + 18, self.xs - 18), rng.uniform(EF + 16, BOT - 18),
                     rng.uniform(0, 6.3), rng.uniform(0, 6.3)) for _ in range(26)]
        self.sea = [p for p in self.sea if not (abs(p[0] - self.xe) < 26 and p[1] < EF + 36)]
        self.top = [(x, rng.uniform(0, 6.3)) for x in np.linspace(self.mx0 + 22, self.xs - 22, 6)
                    if abs(x - self.xe) > 30]

    def dot(self, cr, x, y, a=1.0, s=1.0):
        cr.arc(x, y, R_E * s, 0, 2 * math.pi); cr.set_source_rgba(*rgb(NAVY, a)); cr.fill_preserve()
        cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(2); cr.stroke()

    def arrow(self, cr, x, y0, y1, color, a, lw=4.0, head=True):
        if a <= 0.01 or abs(y1 - y0) < 2: return
        cr.set_source_rgba(*rgb(color, a)); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        hl = 16 if head else 0
        d = -1 if y1 < y0 else 1
        cr.move_to(x, y0); cr.line_to(x, y1 - d * hl * 0.6); cr.stroke()
        if head:
            cr.move_to(x, y1); cr.line_to(x - 8, y1 - d * hl); cr.line_to(x + 8, y1 - d * hl); cr.close_path(); cr.fill()

    def draw_static(self, cr, t):
        # metal: filled electron sea up to E_F
        rrect(cr, self.mx0, EF, self.xs - self.mx0, BOT - EF, 14)
        cr.set_source_rgba(*rgb(SLAB_FILL)); cr.fill_preserve()
        cr.set_source_rgba(*rgb(NAVY)); cr.set_line_width(4); cr.stroke()
        for x, y, a, b in self.sea:
            self.dot(cr, x + 4 * math.sin(1.7 * t + a), y + 3 * math.sin(2.2 * t + b))
        for x, a in self.top:
            self.dot(cr, x + 3 * math.sin(2.0 * t + a), EF + 1.5 * math.sin(2.6 * t + a))
        # surface barrier: wall from E_F up to E_vac, then vacuum level outside
        cr.set_source_rgba(*rgb(NAVY)); cr.set_line_width(4); cr.set_line_join(cairo.LINE_JOIN_ROUND)
        cr.move_to(self.xs, EF + 14); cr.line_to(self.xs, EVAC); cr.line_to(self.xr, EVAC); cr.stroke()
        # vacuum-level reference across the metal (dashed)
        cr.set_dash([10, 9]); cr.set_line_width(2); cr.set_source_rgba(*rgb(NAVY, 0.45))
        cr.move_to(self.mx0 - 40, EVAC); cr.line_to(self.xs, EVAC); cr.stroke(); cr.set_dash([])
        # work-function bracket
        bx = self.mx0 - 32
        cr.set_source_rgba(*rgb(NAVY, 0.85)); cr.set_line_width(3)
        cr.move_to(bx, EF - 4); cr.line_to(bx, EVAC + 4); cr.stroke()
        for y, d in ((EF, 1), (EVAC, -1)):
            cr.move_to(bx, y); cr.line_to(bx - 7, y + d * 13); cr.line_to(bx + 7, y + d * 13); cr.close_path(); cr.fill()
            cr.move_to(bx - 12, y); cr.line_to(bx + 12, y); cr.stroke()

    def packet(self, cr, c, a):
        u = np.linspace(-PK_L / 2, PK_L / 2, 180)
        y = PK_A * np.exp(-(u / (PK_L * 0.26)) ** 2) * np.cos(2 * np.pi * u / self.lam)
        pts = c + u[:, None] * DIRP + y[:, None] * NRM
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.set_source_rgba(*rgb(self.col, a)); cr.set_line_width(4.6)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

    def draw_dynamic(self, cr, t):
        hgt = self.E * SC
        ytop = EF - hgt
        ax = self.xe - 26                      # hν arrow sits just left of the electron path
        # which event is active
        ev = max([e for e in EVENTS if e <= t], default=None)
        nxt = min([e for e in EVENTS if e > t], default=None)
        # incoming photon
        if nxt is not None and nxt - t < PATH / C_PH:
            dt = nxt - t
            c = np.array([self.xe, EF - 6]) - DIRP * C_PH * dt
            cr.save(); cr.rectangle(self.x0, 0, self.w, EF - 4); cr.clip()
            self.packet(cr, c, smooth((1 - dt / (PATH / C_PH)) / 0.3)); cr.restore()
        if ev is None:
            self.dot(cr, self.xe, EF); return
        a = t - ev
        # absorption flash
        if a < 0.45:
            k = a / 0.45
            cr.arc(self.xe, EF, 8 + 36 * k, 0, 2 * math.pi)
            cr.set_source_rgba(*rgb(self.col, 0.55 * (1 - k))); cr.set_line_width(3.5 * (1 - k) + 0.5); cr.stroke()
        rise = smooth(a / T_RISE)
        y_now = EF - hgt * rise
        if self.K <= 0:
            # bound: lifted by hν < W, falls back
            fall = smooth((a - T_RISE - T_HOLD) / 0.5)
            y_e = EF - hgt * rise * (1 - fall)
            fade = 1 - smooth((a - T_RISE - T_HOLD - 0.3) / 0.6)
            self.arrow(cr, ax, EF, EF - hgt * rise, self.col, fade)
            self.dot(cr, self.xe, y_e); return
        # escapes: arrow to E_vac (spent on W) + surplus above E_vac (kinetic energy)
        t_go = T_RISE + T_HOLD
        fade = 1 - smooth((a - t_go - 0.6) / 0.8)
        y_vac_part = max(y_now, EVAC)
        self.arrow(cr, ax, EF, y_now, self.col, fade, head=True)
        if y_now < EVAC:   # highlight kinetic part
            cr.rectangle(ax - 12, y_now + 8, 24, EVAC - y_now - 8)
            cr.set_source_rgba(*rgb(self.col, 0.22 * fade)); cr.fill()
        if a < t_go:
            self.dot(cr, self.xe, y_now)
        else:
            x = self.xe + self.v * (a - t_go)
            al = 1 - smooth((x - (self.xr - 90)) / 80)
            if al > 0.01:
                tail = x - self.v * min(a - t_go, 0.24)
                g = cairo.LinearGradient(tail, ytop, x, ytop)
                r_, g_, b_, _ = rgb(NAVY)
                g.add_color_stop_rgba(0, r_, g_, b_, 0); g.add_color_stop_rgba(1, r_, g_, b_, 0.45 * al)
                cr.move_to(tail, ytop); cr.line_to(x, ytop); cr.set_source(g)
                cr.set_line_width(2 * R_E * 0.8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
                self.dot(cr, x, ytop, al)
            reg = smooth((a - t_go - 0.7) / 0.6)
            if reg > 0: self.dot(cr, self.xe, EF, reg, 0.6 + 0.4 * reg)

    def draw(self, cr, t):
        cr.save(); cr.rectangle(self.x0, 0, self.w, H); cr.clip()
        self.draw_static(cr, t); self.draw_dynamic(cr, t)
        cr.restore()


def render(out, stills=None):
    w = W_ // 3
    cols = [Col(i * w, w, c, l, E, 40 + i) for i, (c, l, E) in enumerate(CASES)]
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
        for c in cols: c.draw(cr, t)
        surf.flush()
        if proc: proc.stdin.write(bytes(surf.get_data()))
        else: surf.write_to_png(f"{out}_{f:04d}.png")
    if proc:
        proc.stdin.close()
        if proc.wait() == 0: os.replace(tmp, out)


if __name__ == "__main__":
    st = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
    render(sys.argv[1], st)
