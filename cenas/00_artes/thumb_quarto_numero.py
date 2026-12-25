"""Elemento para a thumbnail do vídeo 09 ("Pauli e o enigmático quarto número quântico"): PNG transparente,
recortado justo, para compor sobre a área amarela da thumb (o Pauli de perfil olha para ele).

Quatro casas em fila: n, ℓ, m_ℓ (brancas, símbolos em navy, Avenir de estilo.tipo) e a quarta, maior, em laranja
(o laranja do logo Verve, #dc7545, amostrado da thumb) com um "?" branco. Sem setas ↑↓: o título promete um enigma
e, em 1924, o quarto número ainda não era o spin. Nada de dourado: some no fundo amarelo.

Uso:  .venv/bin/python cenas/00_artes/thumb_quarto_numero.py renders/00_artes/thumb_quarto_numero.png
      (--prev: escala 1, para conferir)
"""
import sys, os, math
import cairo
from estilo import *
from estilo.tipo import Equacao, T, Idx

LARANJA = hexc("#dc7545")
W_, H_ = 1600, 560                       # tela do elemento (escala 1)
L, LQ, GAP, R = 300.0, 380.0, 50.0, 42.0  # lado das casas, lado da 4ª, vão, raio dos cantos
YC = H_ / 2


def sombra(cr, x, y, w, h, r):
    for i in range(14):
        e = 1 + i * 1.6
        rrect(cr, x - e + 4, y - e + 10, w + 2 * e, h + 2 * e, r + e)
        cr.set_source_rgba(*SHADOW, 0.022); cr.fill()


def casa(cr, x, y, lado, fundo, borda):
    sombra(cr, x, y, lado, lado, R)
    rrect(cr, x, y, lado, lado, R); cr.set_source_rgb(*fundo); cr.fill_preserve()
    cr.set_source_rgba(*borda, 0.9); cr.set_line_width(5); cr.stroke()


class Thumb:
    def __init__(self):
        self.sim = [Equacao(T("n"), 205, NAVY), Equacao(T("ℓ"), 205, NAVY),
                    Equacao(Idx(T("m"), sub=T("ℓ")), 205, NAVY)]
        self.q = Equacao(T("?", it=False), 300, (1.0, 1.0, 1.0))

    def draw(self, cr, t):
        x = (W_ - (3 * L + 3 * GAP + LQ)) / 2
        for eq in self.sim:
            casa(cr, x, YC - L / 2, L, (1.0, 1.0, 1.0), NAVY)
            eq.draw(cr, x + L / 2, YC + 6, "c")
            x += L + GAP
        casa(cr, x, YC - LQ / 2, LQ, LARANJA, LARANJA)
        self.q.draw(cr, x + LQ / 2, YC + 8, "c", glow=0.6)


if __name__ == "__main__":
    out = sys.argv[1]; base = out[:-4]
    escala = 1 if "--prev" in sys.argv else 2

    class Fig(Thumb):
        def draw(self, cr, t): cr.scale(escala, escala); super().draw(cr, t)
    render(Fig(), base, [0.0], size=(W_ * escala, H_ * escala), fundo=False)
    os.replace(f"{base}_0000.png", out)
