"""estilo_base.py — shared visual vocabulary for the quantum-physics animation series.
Import in any new animation:  from estilo_base import *
Then subclass/define a scene with .DUR and .draw(cr, t), and call render(scene, "out.mp4").
"""
import os, math, subprocess
import numpy as np
import cairo

# ---------------------------------------------------------------- canvas
W, H, FPS = 1920, 1080, 30


def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


# ---------------------------------------------------------------- palette
NAVY = hexc("#14395b")
BLUES = [hexc(c) for c in ("#14395b", "#1f6f9c", "#2a9bc4", "#7fcdea", "#b7e3f3", "#4c8fb0")]
TEAL = hexc("#2a9bc4")
GOLD = hexc("#d9a62e")
SLAB = hexc("#eaf0f5"); SLAB_ALT = hexc("#f3eee4"); BOX_TINT = hexc("#f4f8fb")
ION_F = hexc("#bcdcec"); ION_E = hexc("#4c8fb0")
SHADOW = hexc("#8fa6b6")
RED, YEL, BLU = hexc("#d8433b"), hexc("#e2a50f"), hexc("#2f63cf")
XRAY = hexc("#5b3fc4")
LAM_PX = {"red": 46, "yellow": 33, "blue": 24}      # drawn carrier wavelength (px)

# standard sizes
R_E = 9.5            # electron radius
R_ION = 21
PK_L, PK_A, PK_LW = 150, 17, 4.6


# ---------------------------------------------------------------- easing
def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def lerp(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(len(a)))


# ---------------------------------------------------------------- colour from wavelength
def wl_rgb(lam):
    """Visible wavelength (nm) -> RGB tuned for white background (yellows pushed to amber)."""
    if lam < 440: r, g, b = -(lam - 440) / 60, 0, 1
    elif lam < 490: r, g, b = 0, (lam - 440) / 50, 1
    elif lam < 510: r, g, b = 0, 1, -(lam - 510) / 20
    elif lam < 580: r, g, b = (lam - 510) / 70, 1, 0
    elif lam < 645: r, g, b = 1, -(lam - 645) / 65, 0
    else: r, g, b = 1, 0, 0
    g *= 1 - 0.25 * math.exp(-((lam - 575) / 28) ** 2)
    f = 0.55 + 0.45 * (lam - 380) / 40 if lam < 420 else (0.55 + 0.45 * (780 - lam) / 80 if lam > 700 else 1)
    c = np.array([r, g, b]) * f
    lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    if lum > 0.58: c *= 0.58 / lum
    return tuple(np.clip(c * 0.92 + 0.02, 0, 1))


# ---------------------------------------------------------------- primitives
def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


def electron(cr, x, y, a=1.0, s=1.0, col=NAVY):
    cr.arc(x, y, R_E * s, 0, 2 * math.pi); cr.set_source_rgba(*col, a); cr.fill_preserve()
    cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(2 * min(s, 1.5)); cr.stroke()


def particle(cr, x, y, r, col, a=0.96, rim=2.2):
    """Atom / gas particle with soft shadow."""
    cr.arc(x + 3, y + 4, r, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22); cr.fill()
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*col, a); cr.fill_preserve()
    cr.set_source_rgba(1, 1, 1, 1); cr.set_line_width(rim); cr.stroke()


def ion(cr, x, y, r=R_ION):
    cr.arc(x + 2, y + 3, r, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22); cr.fill()
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(*ION_F, 1); cr.fill_preserve()
    cr.set_source_rgba(*ION_E, 1); cr.set_line_width(2.4); cr.stroke()


def packet(cr, c, d, lam_px, a=1.0, col=TEAL, L=PK_L, A=PK_A, lw=PK_LW, glow=0.0):
    """Photon wave packet centred at c, travelling along unit vector d (screen coords).
    glow > 0: soft halo under the curve (highlight scenes; default off keeps the series look)."""
    if a <= 0.01: return
    d = np.asarray(d, float); n = np.array([-d[1], d[0]])
    u = np.linspace(-L / 2, L / 2, 220)
    y = A * np.exp(-(u / (L * 0.26)) ** 2) * np.cos(2 * np.pi * u / lam_px)
    pts = np.asarray(c) + u[:, None] * d + y[:, None] * n
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    passes = [(lw * 4.5, 0.07 * glow), (lw * 2.4, 0.14 * glow)] if glow > 0 else []
    for w_, al in passes + [(lw, 1.0)]:
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.set_source_rgba(*col, a * al); cr.set_line_width(w_); cr.stroke()


def flash(cr, x, y, age, col, rmax=38, dur=0.45):
    """Absorption / collision ring."""
    if 0 <= age < dur:
        k = age / dur
        cr.arc(x, y, 8 + rmax * k, 0, 2 * math.pi)
        cr.set_source_rgba(*col, 0.55 * (1 - k)); cr.set_line_width(3.5 * (1 - k) + 0.5); cr.stroke()


def flying_electron(cr, p0, v, age, alpha=1.0, s=1.0):
    """Ejected electron with gradient trail (length = v*0.24 s)."""
    p = np.asarray(p0) + np.asarray(v) * age
    tail = p - np.asarray(v) * min(age, 0.24)
    g = cairo.LinearGradient(*tail, *p)
    g.add_color_stop_rgba(0, *NAVY, 0); g.add_color_stop_rgba(1, *NAVY, 0.45 * alpha)
    cr.move_to(*tail); cr.line_to(*p); cr.set_source(g)
    cr.set_line_width(2 * R_E * 0.8 * s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    electron(cr, *p, alpha, s)


def arrow(cr, x0, y0, x1, y1, col=NAVY, a=1.0, lw=3.5, head=16):
    if a <= 0.01: return
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 2: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    cr.set_source_rgba(*col, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x0, y0); cr.line_to(x1 - ux * head * 0.6, y1 - uy * head * 0.6); cr.stroke()
    cr.move_to(x1, y1); cr.line_to(x1 - ux * head - uy * 8, y1 - uy * head + ux * 8)
    cr.line_to(x1 - ux * head + uy * 8, y1 - uy * head - ux * 8); cr.close_path(); cr.fill()


def metal_slab(cr, x0, y0, w, h, fill=SLAB):
    rrect(cr, x0, y0, w, h, 16)
    cr.set_source_rgba(*fill, 1); cr.fill_preserve(); cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.stroke()


def container(cr, x0, y0, w, h):
    rrect(cr, x0, y0, w, h, 30)
    cr.set_source_rgba(*BOX_TINT, 1); cr.fill_preserve(); cr.set_source_rgba(*NAVY, 1); cr.set_line_width(7); cr.stroke()


def beam_glow(cr, a_pts, b_pts, col, strength):
    """Translucent light beam: polygon from far end (b) to target (a), gradient along the path."""
    (ax0, ay0), (ax1, ay1) = a_pts; (bx0, by0), (bx1, by1) = b_pts
    g = cairo.LinearGradient((bx0 + bx1) / 2, (by0 + by1) / 2, (ax0 + ax1) / 2, (ay0 + ay1) / 2)
    g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(0.55, *col, strength * 0.6); g.add_color_stop_rgba(1, *col, strength)
    cr.move_to(bx0, by0); cr.line_to(ax0, ay0); cr.line_to(ax1, ay1); cr.line_to(bx1, by1); cr.close_path()
    cr.set_source(g); cr.fill()


def dashed_line(cr, pts, col=NAVY, a=0.45, lw=2, dash=(10, 9)):
    cr.set_dash(list(dash)); cr.set_line_width(lw); cr.set_source_rgba(*col, a)
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.stroke(); cr.set_dash([])


def fold(x, a, b):
    """Specular reflection between walls a and b (apply to each coordinate of an unbounded path)."""
    Wd = b - a; y = np.mod(x - a, 2 * Wd)
    return np.where(y <= Wd, a + y, a + 2 * Wd - y)


# ---------------------------------------------------------------- atom / orbit elements
def orbita(cr, cx, cy, r, a=0.42, lw=2.0, dash=(3, 7), k=1.0):
    """Electron orbit: thin dotted navy circle. dash=None -> solid (used for the faint classical continuum).
    k < 1: orbit seen in perspective (ellipse with vertical semi-axis k*r)."""
    if a <= 0.005 or r <= 0: return
    if dash: cr.set_dash(list(dash))
    cr.save(); cr.translate(cx, cy); cr.scale(1, k)
    cr.new_sub_path(); cr.arc(0, 0, r, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(*NAVY, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.set_dash([])


def trajetoria(cr, pts, a=0.28, lw=1.8, col=NAVY):
    """Path already travelled (e.g. classical death spiral): thin solid line."""
    if len(pts) < 2 or a <= 0.005: return
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*col, a); cr.set_line_width(lw)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()


def rastro_curvo(cr, pts, a=1.0, s=1.0):
    """Gradient trail along a curved path (oldest point first), same look as flying_electron's trail."""
    n = len(pts)
    if n < 2: return
    cr.set_line_width(2 * R_E * 0.8 * s); cr.set_line_cap(cairo.LINE_CAP_BUTT)
    for i in range(n - 1):
        cr.move_to(*pts[i]); cr.line_to(*pts[i + 1])
        cr.set_source_rgba(*NAVY, 0.45 * a * (i + 1) / (n - 1)); cr.stroke()


def frentes(cr, cx, cy, t, nasc, C, rmax, col=TEAL):
    """Classical emission wavefronts: rings centred on (cx, cy).
    nasc: list of (t_emit, r_emit, strength 0..1). Ring radius = r_emit + C (t - t_emit);
    opacity falls with distance, line width grows with strength."""
    for te, r0, s in nasc:
        if t < te: continue
        r = r0 + C * (t - te)
        if r > rmax: continue
        al = (0.38 + 0.5 * s) * (1 - ((r - r0) / (rmax - r0)) ** 1.5) * smooth((r - r0) / 30)
        if al <= 0.005: continue
        cr.new_sub_path(); cr.arc(cx, cy, r, 0, 2 * math.pi)
        cr.set_source_rgba(*col, al); cr.set_line_width(2.8 + 1.8 * s); cr.stroke()


# ---------------------------------------------------------------- glow ("glamour") elements for highlight scenes
def brilho(cr, x, y, r, col, a=1.0):
    """Soft radial halo: colour at the centre fading to transparent at radius r."""
    if a <= 0.01 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, 0.55 * a); g.add_color_stop_rgba(0.35, *col, 0.22 * a); g.add_color_stop_rgba(1, *col, 0)
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(g); cr.fill()


def estouro(cr, x, y, age, col, dur=0.6, rmax=70, nraios=10, rot=0.0, inverso=False):
    """Burst for emission in highlight scenes: short radial rays that fly out and fade.
    inverso=True: implosion for absorption (rays converge onto the point and vanish at age = dur)."""
    if not (0 <= age < dur): return
    k = age / dur
    if inverso:
        e = 1 - k ** 2                      # sai de longe e converge
        al = 0.9 * smooth(k / 0.4)
        wl = 0.6 + 3.2 * k
    else:
        e = 1 - (1 - k) ** 3
        al = 0.9 * (1 - k)
        wl = 3.2 * (1 - k) + 0.6
    r0, r1 = 14 + rmax * 0.55 * e, 14 + rmax * e
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(nraios):
        f = rot + 2 * math.pi * i / nraios
        c, s_ = math.cos(f), math.sin(f)
        cr.move_to(x + r0 * c, y + r0 * s_); cr.line_to(x + r1 * c, y + r1 * s_)
        cr.set_source_rgba(*col, al); cr.set_line_width(wl); cr.stroke()


COR_NIVEL = {1: hexc("#14395b"), 2: hexc("#1f6f9c"), 3: hexc("#2a9bc4"), 4: hexc("#7fcdea"), 5: hexc("#b7e3f3")}


def halo_traco(cr, build, col, a=1.0, lw=4.0):
    """Only the soft halo of a stroke (no core): used to make a coloured line 'light up' in another colour."""
    if a <= 0.01: return
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    for w_, al in ((lw * 5.0, 0.10), (lw * 2.6, 0.22)):
        cr.new_path(); build(); cr.set_source_rgba(*col, a * al); cr.set_line_width(w_); cr.stroke()


def traco_brilho(cr, build, col, a=1.0, lw=4.0, glow=1.0):
    """Stroke with a soft halo. build() must create the path (it is called once per pass)."""
    if a <= 0.01: return
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    for w_, al in ((lw * 4.0, 0.06 * glow), (lw * 2.2, 0.13 * glow), (lw, 1.0)):
        if al <= 0: continue
        cr.new_path(); build(); cr.set_source_rgba(*col, a * al); cr.set_line_width(w_); cr.stroke()


def orbita_estacionaria(cr, cx, cy, r, col, a=1.0, lw=4.0, glow=1.0, frac=1.0, k=1.0):
    """Stationary orbit for highlight scenes: solid coloured ring with halo. frac < 1 draws only an arc (entry)."""
    if frac <= 0: return
    def b():
        cr.save(); cr.translate(cx, cy); cr.scale(1, k)
        cr.arc_negative(0, 0, r, -math.pi / 2, -math.pi / 2 - 2 * math.pi * min(frac, 1.0)); cr.restore()
    traco_brilho(cr, b, col, a, lw, glow)


def nivel(cr, x0, x1, y, col, a=1.0, lw=5.0, glow=1.0, frac=1.0):
    """Energy level for highlight scenes: coloured line with halo; frac < 1 draws it left to right."""
    if frac <= 0: return
    traco_brilho(cr, lambda: (cr.move_to(x0, y), cr.line_to(x0 + (x1 - x0) * min(frac, 1.0), y)), col, a, lw, glow)


def seta_brilho(cr, x0, y0, x1, y1, col, a=1.0, lw=6.0, head=24, glow=1.0):
    """Straight arrow with halo (transition arrows in level diagrams)."""
    L = math.hypot(x1 - x0, y1 - y0)
    if a <= 0.01 or L < 2: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * head * 0.7, y1 - uy * head * 0.7
    traco_brilho(cr, lambda: (cr.move_to(x0, y0), cr.line_to(bx, by)), col, a, lw, glow)
    hw = head * 0.48
    def tri():
        cr.move_to(x1, y1); cr.line_to(x1 - ux * head - uy * hw, y1 - uy * head + ux * hw)
        cr.line_to(x1 - ux * head + uy * hw, y1 - uy * head - ux * hw); cr.close_path()
    for w_, al in ((lw * 2.2, 0.13 * glow), (0, 1.0)):
        cr.new_path(); tri(); cr.set_source_rgba(*col, a * al)
        if w_: cr.set_line_width(w_); cr.stroke()
        else: cr.fill()


# ---------------------------------------------------------------- graphs and diagram arrows
def eixos(cr, x0, y0, xlen, ylen, a=1.0):
    """Graph axes: navy 3.5 px with arrow heads, origin (x0, y0), no numbers."""
    arrow(cr, x0 - 20, y0, x0 + xlen, y0, NAVY, a, 3.5, 18)
    arrow(cr, x0, y0 + 20, x0, y0 - ylen, NAVY, a, 3.5, 18)


def tick(cr, x, y, vertical=True, a=1.0, size=9):
    """Unlabelled tick: vertical=True for ticks on the horizontal axis."""
    if a <= 0.01: return
    cr.set_source_rgba(*NAVY, a); cr.set_line_width(3); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if vertical: cr.move_to(x, y - size); cr.line_to(x, y + size)
    else: cr.move_to(x - size, y); cr.line_to(x + size, y)
    cr.stroke()


def ponto(cr, x, y, a=1.0, s=1.0, col=NAVY, vazio=False):
    """Data point: disc r = 9.5 with white rim; vazio=True -> open circle ("null" point)."""
    if a <= 0.01: return
    cr.new_sub_path(); cr.arc(x, y, R_E * s, 0, 2 * math.pi)
    if vazio:
        cr.set_source_rgba(1, 1, 1, a); cr.fill_preserve()
        cr.set_source_rgba(*col, a); cr.set_line_width(3); cr.stroke()
    else:
        cr.set_source_rgba(*col, a); cr.fill_preserve()
        cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(2); cr.stroke()


def curva(cr, pts, a=1.0, lw=4.0, dash=None, col=NAVY):
    """Theory line/curve (navy 4 px). dash=(12, 10) for extrapolation, (3, 8) for guides."""
    if len(pts) < 2 or a <= 0.01: return
    if dash: cr.set_dash(list(dash))
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*col, a); cr.set_line_width(lw)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    cr.set_dash([])


def seta_curva(cr, pts, col=GOLD, a=1.0, lw=4.0, head=18):
    """Curved arrow along a polyline (head at the last point)."""
    pts = [np.asarray(p, float) for p in pts]
    if len(pts) < 2 or a <= 0.01: return
    d = pts[-1] - pts[-2]; L = np.linalg.norm(d)
    if L < 1e-6: return
    u = d / L; nrm = np.array([-u[1], u[0]]); tip = pts[-1]; base = tip - u * head
    cr.move_to(*pts[0])
    for p in pts[1:-1]: cr.line_to(*p)
    cr.line_to(*(tip - u * head * 0.6))
    cr.set_source_rgba(*col, a); cr.set_line_width(lw)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    cr.move_to(*tip); cr.line_to(*(base + nrm * 8)); cr.line_to(*(base - nrm * 8)); cr.close_path(); cr.fill()


# ---------------------------------------------------------------- physics helpers
H_EV = 4.1357e-15          # Planck, eV s


def photon_eV(lam_nm): return 1239.84 / lam_nm


def compton(th, lam0=2.0):
    """Exact Compton kinematics in units of lambda_C and m_e c. th: scattering angle (rad, + = CCW).
    Returns lam1, electron angle (rad), electron v/c, p_e, p_out, p_in (math coords, y up)."""
    lam1 = lam0 + (1 - math.cos(th))
    pin = np.array([1 / lam0, 0.0]); pout = np.array([math.cos(th), math.sin(th)]) / lam1
    pe = pin - pout; K = 1 / lam0 - 1 / lam1
    return lam1, math.atan2(pe[1], pe[0]), np.linalg.norm(pe) / (1 + K), pe, pout, pin


# ---------------------------------------------------------------- render pipeline
def _bgra_direto(surf, w, h):
    """O cairo guarda alfa pré-multiplicado; o ffmpeg (bgra) espera alfa direto: desfaz a multiplicação."""
    a = np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :w].astype(np.float32)
    al = a[..., 3:4]
    rgb = np.where(al > 0, a[..., :3] * 255.0 / np.maximum(al, 1), 0)
    return np.concatenate([np.clip(rgb + 0.5, 0, 255), al], -1).astype(np.uint8).tobytes()


def render(scene, out, stills=None, size=(W, H), fps=FPS, fundo=None):
    """scene: object with .DUR (s) and .draw(cr, t). stills: list of times -> PNG previews instead of video.
    Fundo branco por padrão (out *.mp4 -> H.264; stills -> PNG branco). Transparente só sob pedido do Eudão:
      out *.mov -> ProRes 4444 com alfa (qscale 11, alfa de 8 bits; ~6 MB/s). fundo=False força PNG transparente."""
    w, h = size
    alfa = out.endswith(".mov")
    if fundo is None: fundo = not alfa
    if alfa: fundo = False
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    cr = cairo.Context(surf); cr.set_antialias(cairo.ANTIALIAS_BEST)
    proc = None
    if stills is None:
        tmp = out[:-4] + ".part" + out[-4:]
        cod = (["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-alpha_bits", "8", "-qscale:v", "11",
                "-vendor", "apl0"] if alfa else
               ["-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart"])
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                                 "-s", f"{w}x{h}", "-r", str(fps), "-i", "-"] + cod + [tmp], stdin=subprocess.PIPE)
        frames = range(int(scene.DUR * fps))
    else:
        frames = [round(s * fps) for s in stills]
    for f in frames:
        t = f / fps
        if fundo: cr.set_source_rgb(1, 1, 1); cr.paint()
        else: cr.save(); cr.set_operator(cairo.OPERATOR_CLEAR); cr.paint(); cr.restore()
        cr.save(); scene.draw(cr, t); cr.restore()
        surf.flush()
        if proc: proc.stdin.write(_bgra_direto(surf, w, h) if alfa else bytes(surf.get_data()))
        else: surf.write_to_png(f"{out}_{f:04d}.png")
    if proc:
        proc.stdin.close()
        if proc.wait() == 0: os.replace(tmp, out)
