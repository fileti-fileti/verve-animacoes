"""Photoelectric effect — two matched animations.
python3 foto.py intensidade|frequencia out.mp4 [--frames t1,t2,...]
"""
import sys, os, math, subprocess
import numpy as np
import cairo

W, H, FPS, DUR = 1920, 1080, 30, 16.0
NF = int(DUR * FPS)

NAVY = "#14395b"; STEEL = "#4c8fb0"; SLAB_FILL = "#eaf0f5"
ION_FILL = "#bcdcec"; ION_EDGE = "#4c8fb0"; ELEC = NAVY
RED, YEL, BLU = "#d8433b", "#e2a50f", "#2f63cf"

SURF_Y = 790          # metal surface
SLAB_H = 200
C_PH = 820            # photon speed (px/s)
PATH = 640            # photon path length before impact
ANG = math.radians(70)                     # incidence, measured below horizontal
DIRP = np.array([math.cos(ANG), math.sin(ANG)])
NRM = np.array([-DIRP[1], DIRP[0]])
PK_L, PK_A = 150, 17  # packet envelope length, amplitude
R_E, R_ION = 9.5, 21


def rgb(h, a=1.0):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


class Panel:
    """One metal slab + beam. rate: photons/s; lam: carrier wavelength; ve: electron speed (0 -> below threshold)."""

    def __init__(self, x0, w, color, lam, rate, ve, glow, seed, half=100):
        self.x0, self.w, self.col, self.lam, self.ve, self.glow = x0, w, color, lam, ve, glow
        rng = np.random.default_rng(seed)
        self.rng = rng
        sx0, sx1 = x0 + 50, x0 + w - 50
        self.sx0, self.sx1 = sx0, sx1
        # ion lattice (two rows) + conduction electrons
        self.ions = []
        nI = int((sx1 - sx0) // 92)
        for row, yy in enumerate((SURF_Y + 70, SURF_Y + 145)):
            off = 46 if row else 0
            for k in range(nI):
                x = sx0 + 46 + off + k * 92
                if x < sx1 - 30: self.ions.append((x, yy))
        self.bulk = []
        for _ in range(int((sx1 - sx0) / 30)):
            self.bulk.append((rng.uniform(sx0 + 20, sx1 - 20), rng.uniform(SURF_Y + 45, SURF_Y + SLAB_H - 20),
                              rng.uniform(0, 6.3), rng.uniform(0, 6.3)))
        # ejectable surface electrons
        n_s = int((sx1 - sx0) // 46)
        xs = np.linspace(sx0 + 28, sx1 - 28, n_s)
        self.surf = [(x + rng.uniform(-8, 8), SURF_Y + 20 + rng.uniform(-3, 3), rng.uniform(0, 6.3), rng.uniform(0, 6.3))
                     for x in xs]
        # beam footprint on the surface
        self.bc = x0 + w * 0.5
        self.half = half
        # schedule impacts
        free_at = np.zeros(len(self.surf))
        self.events = []      # (t_imp, idx, angle)
        t = 0.6
        while t < DUR + 1:
            cand = [i for i, (x, *_r) in enumerate(self.surf)
                    if abs(x - self.bc) < self.half and free_at[i] <= t]
            if cand:
                i = int(rng.choice(cand))
                th = math.radians(rng.uniform(-6, 18))
                self.events.append((t, i, th))
                free_at[i] = t + (1.25 if ve > 0 else 0.8)
            t += rng.uniform(0.7, 1.3) / rate

    def epos(self, i, t):
        x, y, a, b = self.surf[i]
        return np.array([x + 3 * math.sin(2.1 * t + a), y + 2.5 * math.sin(2.7 * t + b)])

    # -------- drawing
    def draw(self, cr, t):
        cr.save()
        cr.rectangle(self.x0, 0, self.w, H); cr.clip()
        self.draw_glow(cr)
        self.draw_slab(cr, t)
        self.draw_photons(cr, t)
        self.draw_electrons(cr, t)
        cr.restore()

    def draw_glow(cr_self, cr):
        s = cr_self
        if s.glow <= 0: return
        L = PATH + 40
        a0 = np.array([s.bc - s.half, SURF_Y]); a1 = np.array([s.bc + s.half, SURF_Y])
        b0 = a0 - DIRP * L; b1 = a1 - DIRP * L
        g = cairo.LinearGradient(*(np.array([s.bc, SURF_Y]) - DIRP * L), s.bc, SURF_Y)
        r_, g_, b_, _ = rgb(s.col)
        g.add_color_stop_rgba(0, r_, g_, b_, 0)
        g.add_color_stop_rgba(0.55, r_, g_, b_, s.glow * 0.6)
        g.add_color_stop_rgba(1, r_, g_, b_, s.glow)
        cr.move_to(*b0); cr.line_to(*a0); cr.line_to(*a1); cr.line_to(*b1); cr.close_path()
        cr.set_source(g); cr.fill()

    def draw_slab(self, cr, t):
        rrect(cr, self.sx0, SURF_Y, self.sx1 - self.sx0, SLAB_H, 16)
        cr.set_source_rgba(*rgb(SLAB_FILL)); cr.fill_preserve()
        cr.set_source_rgba(*rgb(NAVY)); cr.set_line_width(4); cr.stroke()
        for x, y in self.ions:
            cr.arc(x + 2, y + 3, R_ION, 0, 2 * math.pi); cr.set_source_rgba(*rgb("#8fa6b6", 0.22)); cr.fill()
            cr.arc(x, y, R_ION, 0, 2 * math.pi); cr.set_source_rgba(*rgb(ION_FILL)); cr.fill_preserve()
            cr.set_source_rgba(*rgb(ION_EDGE)); cr.set_line_width(2.4); cr.stroke()
        for x, y, a, b in self.bulk:
            self.dot(cr, x + 5 * math.sin(1.7 * t + a), y + 4 * math.sin(2.3 * t + b), 1.0)

    def dot(self, cr, x, y, alpha, scale=1.0):
        r = R_E * scale
        cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*rgb(ELEC, alpha)); cr.fill_preserve()
        cr.set_source_rgba(1, 1, 1, alpha); cr.set_line_width(2); cr.stroke()

    def packet(self, cr, center, alpha):
        u = np.linspace(-PK_L / 2, PK_L / 2, 180)
        env = np.exp(-(u / (PK_L * 0.26)) ** 2)
        y = PK_A * env * np.cos(2 * np.pi * u / self.lam)
        pts = center + u[:, None] * DIRP + y[:, None] * NRM
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.set_source_rgba(*rgb(self.col, alpha)); cr.set_line_width(4.6)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

    def draw_photons(self, cr, t):
        cr.save()
        cr.rectangle(self.x0, 0, self.w, SURF_Y + 1); cr.clip()   # packet sinks into the metal
        for ti, i, th in self.events:
            dt = ti - t
            if 0 < dt < PATH / C_PH + 0.25:
                tgt = np.array([self.surf[i][0], SURF_Y + 4])
                c = tgt - DIRP * C_PH * dt
                trav = 1 - dt / (PATH / C_PH)
                self.packet(cr, c, smooth(trav / 0.3))
        cr.restore()
        # absorption flash
        for ti, i, th in self.events:
            a = t - ti
            if 0 <= a < 0.45:
                x = self.surf[i][0]; k = a / 0.45
                cr.arc(x, SURF_Y + 4, 8 + 38 * k, 0, 2 * math.pi)
                cr.set_source_rgba(*rgb(self.col, 0.55 * (1 - k))); cr.set_line_width(3.5 * (1 - k) + 0.5); cr.stroke()

    def draw_electrons(self, cr, t):
        state = {}
        for ti, i, th in self.events:
            if t >= ti: state[i] = (ti, th)
        for i in range(len(self.surf)):
            base = self.epos(i, t)
            if i not in state:
                self.dot(cr, *base, 1.0); continue
            ti, th = state[i]
            a = t - ti
            if self.ve <= 0:
                # below threshold: kicked, cannot escape, falls back
                T = 0.75
                h = 34 * math.sin(math.pi * min(a / T, 1.0))
                self.dot(cr, base[0], base[1] - h, 1.0); continue
            # ejected
            v = self.ve * np.array([math.sin(th), -math.cos(th)])
            p0 = self.epos(i, ti)
            p = p0 + v * a
            alpha = smooth((p[1] - 230) / 220)
            if alpha > 0.01:
                tail = p - v * min(a, 0.24)
                g = cairo.LinearGradient(*tail, *p)
                r_, g_, b_, _ = rgb(ELEC)
                g.add_color_stop_rgba(0, r_, g_, b_, 0); g.add_color_stop_rgba(1, r_, g_, b_, 0.45 * alpha)
                cr.move_to(*tail); cr.line_to(*p); cr.set_source(g); cr.set_line_width(2 * R_E * 0.8)
                cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
                self.dot(cr, *p, alpha)
            # replacement electron drifts in at the vacated site
            reg = smooth((a - 0.9) / 0.6)
            if reg > 0:
                self.dot(cr, *base, reg, 0.6 + 0.4 * reg)


def build(mode):
    if mode == "intensidade":
        w = W // 2
        return [Panel(0, w, BLU, 24, 0.9, 330, 0.07, 11, 150),
                Panel(w, w, BLU, 24, 4.5, 330, 0.22, 12, 150)]
    if mode == "vermelho_azul":
        w = W // 2
        return [Panel(0, w, RED, 46, 5.0, 0, 0.24, 31, 150),
                Panel(w, w, BLU, 24, 0.9, 400, 0.07, 32, 150)]
    w = W // 3
    return [Panel(0, w, RED, 46, 2.2, 0, 0.12, 21),
            Panel(w, w, YEL, 33, 2.2, 190, 0.12, 22),
            Panel(2 * w, w, BLU, 24, 2.2, 400, 0.12, 23)]


def render(mode, out, stills=None):
    panels = build(mode)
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
        for p in panels: p.draw(cr, t)
        surf.flush()
        if proc: proc.stdin.write(bytes(surf.get_data()))
        else: surf.write_to_png(f"{out}_{f:04d}.png")
    if proc:
        proc.stdin.close()
        if proc.wait() == 0: os.replace(tmp, out)


if __name__ == "__main__":
    st = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
    render(sys.argv[1], sys.argv[2], st)
