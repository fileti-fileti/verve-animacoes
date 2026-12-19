"""Mosaico dos 8 thumbnails da série (referencias/thumbs/thumb_01..08.png) em 1920×1080.
Grade 3×3 de tiles 16:9 (o conjunto também é 16:9); o centro é um cartão da marca (losango recortado do thumb 1
sobre o grafite da barra VERVE). Ordem de leitura por linha = ordem dos episódios.

Uso:
    .venv/bin/python cenas/00_artes/mosaico_thumbs.py renders/00_artes/mosaico_thumbs.mp4     # animação
    .venv/bin/python cenas/00_artes/mosaico_thumbs.py renders/00_artes/mosaico_thumbs.png     # estático (último quadro)
    .venv/bin/python cenas/00_artes/mosaico_thumbs.py renders/00_artes/mosaico_thumbs_alfa.mov --alfa
        fundo transparente e centro vazio (para texto na edição); ProRes 4444 com alfa
"""
import sys, os, math, subprocess
import numpy as np
import cairo
from estilo import smooth, rrect, hexc, render

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
GRAFITE = hexc("#292826"); FUNDO_A, FUNDO_B = hexc("#34322f"), hexc("#201f1d")
AMARELO = hexc("#f6cf3c")
W_T, H_T, GAP = 544.0, 306.0, 28.0
X0 = (1920 - 3 * W_T - 2 * GAP) / 2; Y0 = (1080 - 3 * H_T - 2 * GAP) / 2
LOGO = (30, 22, 228, 228)                 # recorte do losango no thumb 1 (x, y, w, h)


def celula(i):
    c, l = i % 3, i // 3
    return X0 + c * (W_T + GAP), Y0 + l * (H_T + GAP)


class Mosaico:
    DUR = 8.0
    T0, PASSO, D = 0.5, 0.22, 0.8
    ORDEM = [0, 1, 2, 3, 5, 6, 7, 8]       # células dos thumbs 1..8 (a 4 é o centro)

    def __init__(self, alfa=False):
        self.alfa = alfa
        self.th = [cairo.ImageSurface.create_from_png(os.path.join(RAIZ, "referencias", "thumbs", f"thumb_{k:02d}.png"))
                   for k in range(1, 9)]

    def tile(self, cr, x, y, k, fonte, rec=None, fundo=None):
        """k: 0 -> 1 (entrada: sobe 24 px, cresce de 96% e aparece)."""
        if k <= 0.003: return
        s = 0.96 + 0.04 * k; dy = 24 * (1 - k)
        cx, cy = x + W_T / 2, y + H_T / 2 + dy
        cr.save(); cr.translate(cx, cy); cr.scale(s, s); cr.translate(-W_T / 2, -H_T / 2)
        for i in range(10):                                         # sombra suave
            rrect(cr, -i * 1.2, 6 - i * 0.6, W_T + 2.4 * i, H_T + 2.4 * i, 14 + i)
            cr.set_source_rgba(0, 0, 0, 0.035 * k); cr.fill()
        rrect(cr, 0, 0, W_T, H_T, 14); cr.clip()
        if fundo: cr.set_source_rgba(*fundo, 1); cr.paint_with_alpha(k)
        if rec is None:
            sc = W_T / fonte.get_width(); cr.scale(sc, sc)
            cr.set_source_surface(fonte, 0, 0)
        else:
            rx, ry, rw, rh = rec; sc = 0.62 * H_T / rh
            cr.translate(W_T / 2 - rw * sc / 2, H_T / 2 - rh * sc / 2); cr.scale(sc, sc)
            cr.set_source_surface(fonte, -rx, -ry)
            cr.rectangle(0, 0, rw, rh); cr.clip()
        cr.get_source().set_filter(cairo.FILTER_BEST); cr.paint_with_alpha(k)
        cr.restore()
        cr.save(); cr.translate(cx, cy); cr.scale(s, s)                  # filete fino
        rrect(cr, -W_T / 2 + 0.5, -H_T / 2 + 0.5, W_T - 1, H_T - 1, 14)
        cr.set_source_rgba(1, 1, 1, 0.10 * k); cr.set_line_width(1.0); cr.stroke(); cr.restore()

    def draw(self, cr, t):
        if not self.alfa:
            g = cairo.RadialGradient(960, 540, 100, 960, 540, 1150)
            g.add_color_stop_rgb(0, *FUNDO_A); g.add_color_stop_rgb(1, *FUNDO_B)
            cr.set_source(g); cr.paint()
        z = 1.0 + 0.02 * smooth(t / self.DUR)                        # aproximação lenta
        cr.translate(960, 540); cr.scale(z, z); cr.translate(-960, -540)
        if not self.alfa:                                             # na versão com alfa, o centro fica vazio
            x, y = celula(4)
            k = smooth((t - 0.15) / self.D)
            self.tile(cr, x, y, k, self.th[0], LOGO, GRAFITE)
            cr.set_source_rgba(*AMARELO, k); cr.rectangle(x + W_T / 2 - 46, y + H_T - 34, 92 * k, 4); cr.fill()
        for j, cel in enumerate(self.ORDEM):
            x, y = celula(cel)
            self.tile(cr, x, y, smooth((t - self.T0 - self.PASSO * j) / self.D), self.th[j])


def render_alfa(scene, out, fps=30):
    """ProRes 4444 com alfa. O cairo guarda alfa pré-multiplicado; o ffmpeg (bgra) espera alfa direto: desfaz."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); cr = cairo.Context(surf)
    cr.set_antialias(cairo.ANTIALIAS_BEST)
    tmp = out[:-4] + ".part" + out[-4:]
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1920x1080",
                             "-r", str(fps), "-i", "-", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt",
                             "yuva444p10le", "-alpha_bits", "16", "-vendor", "apl0", tmp], stdin=subprocess.PIPE)
    for f in range(int(scene.DUR * fps)):
        cr.save(); cr.set_operator(cairo.OPERATOR_CLEAR); cr.paint(); cr.restore()
        cr.save(); scene.draw(cr, f / fps); cr.restore(); surf.flush()
        a = np.ndarray((1080, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :1920].astype(np.float32)
        al = a[..., 3:4]; rgb = np.where(al > 0, a[..., :3] * 255.0 / np.maximum(al, 1), 0)
        proc.stdin.write(np.concatenate([np.clip(rgb + 0.5, 0, 255), al], -1).astype(np.uint8).tobytes())
    proc.stdin.close()
    if proc.wait() == 0: os.replace(tmp, out)


if __name__ == "__main__":
    out = sys.argv[1]
    if "--alfa" in sys.argv:
        render_alfa(Mosaico(alfa=True), out); sys.exit()
    if out.endswith(".png"):
        base = out[:-4]; m = Mosaico(); render(m, base, [m.DUR - 1 / 30]); os.replace(f"{base}_{round((m.DUR - 1/30) * 30):04d}.png", out)
    else:
        st = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
        render(Mosaico(), out, st)
