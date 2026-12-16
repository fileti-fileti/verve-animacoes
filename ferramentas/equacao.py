"""Renderiza uma equação (mathtext do matplotlib, subconjunto de LaTeX) em PNG transparente + SVG, para a edição.
Não entra nos vídeos (regra 2): é material à parte para o Eudão sobrepor.

Uso (matplotlib não está no .venv; use o env plots):
    ~/miniforge3/envs/plots/bin/python ferramentas/equacao.py 'L = n\\hbar' renders/04_bohr/equacoes/postulado2
    opções: --cor '#14395b' (navy do guia)  --tam 60 (pt)  --dpi 300
"""
import argparse, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("tex"); ap.add_argument("saida")
ap.add_argument("--cor", default="#14395b"); ap.add_argument("--tam", type=float, default=60)
ap.add_argument("--dpi", type=int, default=300)
a = ap.parse_args()

plt.rcParams["mathtext.fontset"] = "cm"          # Computer Modern, aspecto de LaTeX
os.makedirs(os.path.dirname(a.saida) or ".", exist_ok=True)
fig = plt.figure(figsize=(0.01, 0.01))
fig.text(0, 0, f"${a.tex}$", fontsize=a.tam, color=a.cor)
for ext in ("png", "svg"):
    fig.savefig(f"{a.saida}.{ext}", dpi=a.dpi, transparent=True, bbox_inches="tight", pad_inches=0.15)
print(f"{a.saida}.png / .svg")
