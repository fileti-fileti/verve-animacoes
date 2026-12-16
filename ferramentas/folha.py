"""Monta uma folha de contato com PNGs de prévia (para olhar vários quadros de uma vez).
Uso: python ferramentas/folha.py previews/compton_*.png  [-o previews/folha.png] [-c 2]
"""
import argparse, glob, math
import cairo

ap = argparse.ArgumentParser()
ap.add_argument("imgs", nargs="+")
ap.add_argument("-o", default="previews/folha.png")
ap.add_argument("-c", type=int, default=2, help="colunas")
ap.add_argument("-w", type=int, default=960, help="largura de cada quadro na folha")
a = ap.parse_args()

files = sorted(f for p in a.imgs for f in glob.glob(p) if not f.endswith("folha.png"))
srcs = [cairo.ImageSurface.create_from_png(f) for f in files]
sc = a.w / srcs[0].get_width()
cw, ch = a.w, int(srcs[0].get_height() * sc)
cols = min(a.c, len(srcs)); rows = math.ceil(len(srcs) / cols)
out = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cw + (cols + 1) * 8, rows * ch + (rows + 1) * 8)
cr = cairo.Context(out); cr.set_source_rgb(0.85, 0.87, 0.9); cr.paint()
for i, s in enumerate(srcs):
    r, c = divmod(i, cols)
    cr.save(); cr.translate(8 + c * (cw + 8), 8 + r * (ch + 8)); cr.scale(sc, sc)
    cr.set_source_surface(s, 0, 0); cr.paint(); cr.restore()
out.write_to_png(a.o)
print(f"{len(srcs)} quadros -> {a.o}")
