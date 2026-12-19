"""Animação (16 s): Sommerfeld recruta Pauli (1918, vindo de Viena) e Heisenberg (1920).

Layout em triângulo: Sommerfeld (orientador, retrato maior) no alto, ao centro; Pauli à esquerda e Heisenberg à
direita, embaixo (ordem de chegada = ordem de leitura). Atrás do Sommerfeld, rosetas de elipses (n = 3, k = 1, 2;
núcleo no foco) muito tênues, precessando: a marca dele na velha teoria quântica.
Idades na época da entrada no grupo de Munique (nascimentos: Sommerfeld 5/12/1868, Pauli 25/4/1900,
Heisenberg 5/12/1901): Sommerfeld 49 em 1918, Pauli 18 no outono de 1918, Heisenberg 18 no outono de 1920.
Texto em CAIXA ALTA (estilo.caixa_alta): nomes em medium, ano e idade em light.

Fases:
  0,0–2,2   Sommerfeld surge (escala 0,94 → 1, aro dourado se fecha), rosetas acendem; rótulos
  3,0–4,6   Pauli entra deslizando pela esquerda (vem de Viena) e assenta; aro; rótulos
  4,8–5,8   laço dourado Sommerfeld → Pauli se desenha; pulso nos dois aros
  7,0–8,4   Heisenberg surge no lugar (já estava em Munique); aro; rótulos
  8,6–9,6   laço Sommerfeld → Heisenberg; pulso
  10,6–12,4 síntese: um pulso de luz corre pelos dois laços, do orientador aos alunos, e os aros dos alunos brilham
  12,4–16,0 quadro parado

Uso:  .venv/bin/python cenas/00_artes/sommerfeld_alunos.py renders/00_artes/sommerfeld_alunos.mp4 [--frames t1,t2]
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "05_sommerfeld"))
import numpy as np
import cairo
from estilo import *
from arte_rutherford_bohr import duotom

REF = os.path.join(AQUI, "..", "..", "referencias")
# nome, arquivo, recorte (centro, raio) na foto, centro na tela, raio na tela, rótulos
PESSOAS = {
    "S": ("sommerfeld_velho_foto.png", ((640.0, 600.0), 400.0), (960.0, 345.0), 190.0, "Arnold Sommerfeld", "1918 · 49 anos"),
    "P": ("pauli_foto.png", ((575.0, 585.0), 405.0), (440.0, 640.0), 150.0, "Wolfgang Pauli", "1918 · 18 anos"),
    "H": ("heisenberg_foto.png", ((615.0, 530.0), 375.0), (1480.0, 640.0), 150.0, "Werner Heisenberg", "1920 · 18 anos"),
}
T_IN = {"S": 0.0, "P": 3.0, "H": 7.0}
T_LACO = {"P": 4.8, "H": 8.6}
T_SINT = 10.6


def pulso(t, t0, dur=0.5):
    x = (t - t0) / dur
    return math.sin(math.pi * x) if 0 < x < 1 else 0.0


def laco(c0, r0, c1, r1):
    """Arco suave do aro do orientador ao aro do aluno (bezier), devolvido como polilinha."""
    c0, c1 = np.array(c0), np.array(c1)
    d = c1 - c0; u = d / np.linalg.norm(d)
    p0 = c0 + u * (r0 + 14); p3 = c1 - u * (r1 + 14)
    meio = (p0 + p3) / 2 + np.array([0.0, -28.0])               # arco suave, convexo para cima
    p1 = p0 + (meio - p0) * 0.9; p2 = p3 + (meio - p3) * 0.9
    s = np.linspace(0, 1, 160)[:, None]
    return (1 - s) ** 3 * p0 + 3 * (1 - s) ** 2 * s * p1 + 3 * (1 - s) * s * s * p2 + s ** 3 * p3


def caminho(cr, P):
    def b():
        cr.move_to(*P[0])
        for q in P[1:]: cr.line_to(*q)
    return b


class SommerfeldAlunos:
    DUR = 16.0

    def __init__(self):
        self.img = {}
        for k, (f, rec, *_r) in PESSOAS.items():
            self.img[k] = duotom(cairo.ImageSurface.create_from_png(os.path.join(REF, f)))
        S = PESSOAS["S"]
        self.lacos = {k: laco(S[2], S[3], PESSOAS[k][2], PESSOAS[k][3]) for k in ("P", "H")}

    # ---------------------------------------------------------------- elementos
    def rosetas(self, cr, t):
        """Elipses de Sommerfeld (n = 3; k = 1, 2) com núcleo no foco = centro do retrato, precessando devagar."""
        a_ = smooth(t / 2.2) * 0.12
        if a_ <= 0.005: return
        c = np.array(PESSOAS["S"][2]); a = 255.0; n = 3
        s = np.linspace(0, 2 * math.pi, 300)
        for k, rot0, w in ((1, 20.0, 1.0), (1, 140.0, 1.0), (1, 260.0, 1.0), (2, 80.0, 0.8), (2, 200.0, 0.8), (2, 320.0, 0.8)):
            b = a * k / n; f = math.sqrt(a * a - b * b)
            rot = math.radians(rot0 + 2.0 * t)
            x = f + a * np.cos(s); y = b * np.sin(s)
            X = c[0] + x * math.cos(rot) - y * math.sin(rot); Y = c[1] - (x * math.sin(rot) + y * math.cos(rot))
            cr.move_to(X[0], Y[0])
            for i in range(1, len(X)): cr.line_to(X[i], Y[i])
            cr.close_path(); cr.set_source_rgba(*COR_NIVEL[2], a_ * w); cr.set_line_width(2.0); cr.stroke()

    def retrato(self, cr, k, t):
        f, ((fx, fy), fr), c, R, nome, sub = PESSOAS[k]
        t0 = T_IN[k]
        ka = smooth((t - t0) / 1.0)
        if ka <= 0: return
        x, y = c
        if k == "P":                                           # chega deslizando da esquerda (de Viena)
            x = c[0] - (1 - smooth((t - t0) / 1.6)) * 620
        s = 0.94 + 0.06 * smooth((t - t0) / 1.2)
        Rs = R * s
        cr.push_group()
        for i in range(12):                                    # sombra suave
            cr.arc(x + 3, y + 6, Rs + 1 + i * 1.5, 0, 2 * math.pi)
            cr.set_source_rgba(*SHADOW, 0.022); cr.fill()
        cr.save(); cr.arc(x, y, Rs, 0, 2 * math.pi); cr.clip()
        kk = Rs / fr
        cr.translate(x - fx * kk, y - fy * kk); cr.scale(kk, kk)
        cr.set_source_surface(self.img[k], 0, 0); cr.get_source().set_filter(cairo.FILTER_BEST); cr.paint()
        cr.restore()
        cr.pop_group_to_source(); cr.paint_with_alpha(ka)
        # aro dourado que se fecha; pulsa quando o laço chega e na síntese
        fr_ = smooth((t - t0 - 0.3) / 1.1)
        p = pulso(t, T_LACO.get(k, T_LACO["P"]) + 0.9, 0.7) if k != "S" else max(pulso(t, T_LACO["P"], 0.6), pulso(t, T_LACO["H"], 0.6))
        if k != "S": p = max(p, pulso(t, T_SINT + 1.0, 1.2))
        if fr_ > 0:
            a0 = -math.pi / 2
            traco_brilho(cr, lambda: (cr.new_sub_path(), cr.arc(x, y, Rs + 0.5, a0, a0 + 2 * math.pi * fr_)),
                         GOLD, 0.95, 3.0 + 1.5 * p, 0.6 + 1.2 * p)
        # rótulos (sobem 10 px com fade)
        kl = smooth((t - t0 - 0.9) / 0.8)
        if kl > 0:
            dy = 10 * (1 - kl)
            caixa_alta(cr, nome, c[0], c[1] + R + 62 + dy, 36 if k == "S" else 32, "medium", NAVY, kl)
            caixa_alta(cr, sub, c[0], c[1] + R + 104 + dy, 28 if k == "S" else 26, "light", CINZA_EQ, kl, esp=0.10)

    def lacos_draw(self, cr, t):
        for k, P in self.lacos.items():
            fr_ = smooth((t - T_LACO[k]) / 1.0)
            if fr_ <= 0: continue
            n = max(2, int(len(P) * fr_))
            Q = P[:n]
            traco_brilho(cr, caminho(cr, Q), GOLD, 0.85, 3.0, 0.7)
            if fr_ < 1: brilho(cr, *Q[-1], 22, GOLD, 0.9)
            # síntese: um pulso de luz corre do orientador ao aluno
            u = (t - T_SINT) / 1.2
            if 0 < u < 1:
                j = int(smooth(u) * (len(P) - 1)); brilho(cr, *P[j], 30, GOLD, math.sin(math.pi * u))

    def draw(self, cr, t):
        self.rosetas(cr, t)
        self.lacos_draw(cr, t)
        for k in ("S", "P", "H"): self.retrato(cr, k, t)


if __name__ == "__main__":
    out = sys.argv[1]
    st = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(SommerfeldAlunos(), out, st)
