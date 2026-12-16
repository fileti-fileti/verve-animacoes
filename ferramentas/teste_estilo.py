"""Teste rápido da instalação: desenha um quadro com os elementos do estilo em previews/teste_estilo_*.png"""
from estilo import *


class Teste:
    DUR = 1

    def draw(self, cr, t):
        container(cr, 80, 80, 520, 520)
        for i, (x, y, r) in enumerate([(220, 230, 28), (360, 300, 20), (470, 200, 24), (300, 450, 30), (480, 470, 18)]):
            particle(cr, x, y, r, BLUES[i % len(BLUES)])
        metal_slab(cr, 700, 760, 1100, 200)
        for x in range(760, 1800, 92): ion(cr, x, 860)
        for x in range(740, 1780, 60): electron(cr, x, 780)
        beam_glow(cr, [(1000, 760), (1300, 760)], [(800, 200), (1100, 200)], BLU, 0.15)
        packet(cr, (1050, 480), (0.34, 0.94), LAM_PX["blue"], 1, BLU)
        packet(cr, (1500, 300), (1, 0), LAM_PX["red"], 1, RED)
        packet(cr, (1500, 420), (1, 0), LAM_PX["yellow"], 1, YEL)
        flying_electron(cr, (1300, 760), (120, -380), 0.9)
        flash(cr, 1150, 780, 0.15, BLU)
        arrow(cr, 120, 900, 560, 900)


if __name__ == "__main__":
    render(Teste(), "previews/teste_estilo", stills=[0.5])
    print("ok -> previews/teste_estilo_0015.png")
