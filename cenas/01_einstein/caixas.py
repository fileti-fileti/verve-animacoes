"""Two matched animations: (1) gas atoms in a box, (2) a coherent photon beam in a box.
Usage: python3 anim.py atoms|photons out.mp4 [--frames t1,t2,...  -> writes PNG stills instead]
"""
import sys, math, subprocess
import numpy as np
import cairo

S = 1080            # square output
FPS = 30
DUR = 14.0
NF = int(DUR * FPS)

NAVY = "#14395b"; TEAL = "#2a9bc4"; SKY = "#7fcdea"
PAL = [NAVY, "#1f6f9c", TEAL, SKY, "#b7e3f3", "#4c8fb0"]

# box geometry
M = 110             # outer margin
BOX_LW = 7
R_BOX = 30
X0, Y0 = M + BOX_LW / 2, M + BOX_LW / 2          # inner wall
X1, Y1 = S - M - BOX_LW / 2, S - M - BOX_LW / 2


def hexrgb(h, a=1.0):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def rounded_rect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


def draw_box(cr):
    # very faint inner tint + crisp navy wall
    rounded_rect(cr, M, M, S - 2 * M, S - 2 * M, R_BOX)
    cr.set_source_rgba(*hexrgb("#f4f8fb"))
    cr.fill_preserve()
    cr.set_source_rgba(*hexrgb(NAVY))
    cr.set_line_width(BOX_LW)
    cr.stroke()


def clip_inside(cr):
    rounded_rect(cr, X0, Y0, X1 - X0, Y1 - Y0, R_BOX - BOX_LW / 2)
    cr.clip()


# ------------------------------------------------------------------ atoms
class Gas:
    def __init__(self, n=40, seed=3):
        rng = np.random.default_rng(seed)
        self.r = rng.uniform(17, 32, n)
        self.m = self.r ** 2
        self.col = [PAL[i] for i in rng.integers(0, len(PAL), n)]
        pos = []
        while len(pos) < n:
            i = len(pos)
            p = np.array([rng.uniform(X0 + 40, X1 - 40), rng.uniform(Y0 + 40, Y1 - 40)])
            if all(np.hypot(*(p - q)) > self.r[i] + self.r[j] + 8 for j, q in enumerate(pos)):
                pos.append(p)
        self.p = np.array(pos)
        # Maxwell-like 2D velocities, heavier = slower (equipartition)
        sig = 230 * (22 / self.r)
        self.v = rng.normal(0, 1, (n, 2)) * sig[:, None]

    def step(self, dt):
        p, v, r, m = self.p, self.v, self.r, self.m
        p += v * dt
        # walls
        for k, lo, hi in ((0, X0, X1), (1, Y0, Y1)):
            lo_hit = p[:, k] - r < lo
            p[lo_hit, k] = lo + r[lo_hit]; v[lo_hit, k] = np.abs(v[lo_hit, k])
            hi_hit = p[:, k] + r > hi
            p[hi_hit, k] = hi - r[hi_hit]; v[hi_hit, k] = -np.abs(v[hi_hit, k])
        # elastic pair collisions
        n = len(r)
        for i in range(n):
            d = p[i + 1:] - p[i]
            dist = np.hypot(d[:, 0], d[:, 1])
            for jj in np.nonzero(dist < r[i] + r[i + 1:])[0]:
                j = i + 1 + jj
                nrm = d[jj] / max(dist[jj], 1e-9)
                rel = np.dot(v[i] - v[j], nrm)
                if rel > 0:  # approaching
                    imp = 2 * rel / (m[i] + m[j])
                    v[i] -= imp * m[j] * nrm
                    v[j] += imp * m[i] * nrm
                ov = r[i] + r[j] - dist[jj]
                p[i] -= nrm * ov * m[j] / (m[i] + m[j])
                p[j] += nrm * ov * m[i] / (m[i] + m[j])

    def draw(self, cr):
        for (x, y), r, c in zip(self.p, self.r, self.col):
            cr.arc(x + 3, y + 4, r, 0, 2 * math.pi)          # soft shadow
            cr.set_source_rgba(*hexrgb("#8fa6b6", 0.22)); cr.fill()
        for (x, y), r, c in zip(self.p, self.r, self.col):
            cr.arc(x, y, r, 0, 2 * math.pi)
            cr.set_source_rgba(*hexrgb(c, 0.96)); cr.fill_preserve()
            cr.set_source_rgba(1, 1, 1, 1); cr.set_line_width(2.2); cr.stroke()


# ------------------------------------------------------------------ photons
def fold(x, a, b):
    """Map unbounded coordinate into [a,b] by mirror reflections (specular walls)."""
    W = b - a
    y = np.mod(x - a, 2 * W)
    return np.where(y <= W, a + y, a + 2 * W - y)


class Beam:
    L = 165          # packet length (px)
    A = 20           # amplitude
    LAM = 38         # carrier wavelength
    SPEED = 340      # px/s
    ANG = math.radians(31)

    def __init__(self):
        d = np.array([math.cos(self.ANG), math.sin(self.ANG)])
        nvec = np.array([-d[1], d[0]])
        self.d, self.n = d, nvec
        along = [-290, 0, 290]
        across = [-62, 0, 62]
        start = np.array([(X0 + X1) / 2, (Y0 + Y1) / 2]) - 120 * d
        self.c0 = [start + a * d + b * nvec for a in along for b in across]
        u = np.linspace(-self.L / 2, self.L / 2, 260)
        env = np.exp(-(u / (self.L * 0.24)) ** 2)
        y = self.A * env * np.cos(2 * np.pi * u / self.LAM)   # identical phase in every packet
        self.local = u[:, None] * d + y[:, None] * nvec       # rigid shape (vacuum: v_phase = v_group)

    def draw(self, cr, t):
        shift = self.d * self.SPEED * t
        cr.set_source_rgba(*hexrgb(TEAL))
        cr.set_line_width(5.0)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
        for c in self.c0:
            pts = c + shift + self.local
            xs = fold(pts[:, 0], X0 + 6, X1 - 6)
            ys = fold(pts[:, 1], Y0 + 6, Y1 - 6)
            cr.move_to(xs[0], ys[0])
            for x, y in zip(xs[1:], ys[1:]):
                cr.line_to(x, y)
            cr.stroke()


# ------------------------------------------------------------------ main
def render(mode, out, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    cr = cairo.Context(surf)
    cr.set_antialias(cairo.ANTIALIAS_BEST)
    gas = Gas() if mode == "atoms" else None
    beam = Beam() if mode == "photons" else None
    SUB = 6
    proc = None
    if stills is None:
        tmp = out[:-4] + ".part.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                                 "-s", f"{S}x{S}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16",
                                 "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp],
                                stdin=subprocess.PIPE)
    want = {round(t * FPS) for t in stills} if stills else None
    for f in range(NF):
        t = f / FPS
        if gas is not None and f > 0:
            for _ in range(SUB):
                gas.step(1 / (FPS * SUB))
        if want is not None and f not in want:
            continue
        cr.set_source_rgb(1, 1, 1); cr.paint()
        draw_box(cr)
        cr.save(); clip_inside(cr)
        if gas is not None: gas.draw(cr)
        else: beam.draw(cr, t)
        cr.restore()
        surf.flush()
        if proc:
            proc.stdin.write(bytes(surf.get_data()))
        else:
            surf.write_to_png(f"{out}_{f:04d}.png")
    if proc:
        proc.stdin.close()
        if proc.wait() == 0:
            import os; os.replace(tmp, out)


if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    stills = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(mode, out, stills)
