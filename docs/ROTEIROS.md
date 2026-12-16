# Roteiros das animações entregues

Para cada animação: arquivo, script/modo, duração, tabela de tempos e coordenadas-âncora (px) para rótulos inseridos na edição.

## 01 — Einstein
- **caixa_atomos.mp4 / caixa_fotons.mp4 / lado_a_lado.mp4**: `cenas/01_einstein/caixas.py atoms|photons` — 1080×1080, 14 s. Gás com colisões elásticas × feixe coerente de 9 pacotes com reflexão especular.

## 02 — Efeito fotoelétrico
- **fotoeletrico_intensidade.mp4**: `foto.py intensidade` — 16 s, 2 painéis (azul fraco ~1 fóton/s × forte ~4,5/s), mesma velocidade dos elétrons.
- **fotoeletrico_frequencia.mp4**: `foto.py frequencia` — 16 s, 3 painéis (vermelho/amarelo/azul, mesma taxa).
- **fotoeletrico_vermelho_vs_azul.mp4**: `foto.py vermelho_azul` — 16 s, vermelho intenso não ejeta × azul fraco ejeta rápido.
- **fotoeletrico_energia.mp4**: `energia.py` — 16 s, diagrama de energia 3 colunas; W = 1,9 eV; 700/580/450 nm.
- **fotoeletrico_funcao_trabalho.mp4**: `trabalho.py` — 34 s. Âncoras: cota W em x≈112 (y 430 → 772 metal A / 898 metal B); origem do gráfico (1030, 430).

  | Tempo | Evento |
  |---|---|
  | 1–12 s | metal A, 9 fótons vermelho→violeta, pontos K×ν |
  | 12,6–14,2 s | reta (inclinação h), tick em ν₀ |
  | 14,2–16,3 s | extrapolação até −W, guia ao nível de Fermi |
  | 17–18,6 s | troca para metal B (W = 2,6 eV) |
  | 19–28 s | série do metal B |
  | 28–31 s | reta B paralela |

## 03 — Efeito Compton (λ = 2λc, ~255 keV, para o deslocamento ficar visível)
- **compton_1_experimento.mp4**: `compton.py setup` — 16 s.
- **compton_2_colisao.mp4**: `compton.py colisao` — 15 s. 0–2,6 aproximação; 2,6–6 choque θ = 120°, φ ≈ 21°; 6,8–9 vetores p, p′, pₑ; 9,2–11 triângulo fecha.
- **compton_3_angulo.mp4**: `compton.py angulos` — 25 s. θ = 0…180° de 30 em 30; curva em 19–21 s. Ticks em 90°, 180°, λc, 2λc.
- **compton_4_onda_vs_particula.mp4**: `compton.py onda_particula` — 16 s. Rótulos centrados em x≈480 (clássico) e x≈1440 (quântico).

## 04 — Modelo de Bohr (colapso esticado de ~1,6×10⁻¹¹ s para 8 s; frentes ilustrativas)
- **bohr_1_colapso.mp4**: `bohr.py colapso` — 17 s. Núcleo em (960, 540), órbita r = 330 px. 0–0,8 s fade-in; 0,8–3 órbita estável; 3–4 entra a seta da aceleração; 5–13 emissão + espiral (~10 voltas, frentes cada vez mais próximas e fortes); 13,0 elétron atinge o núcleo; 13–17 frentes saem e o quadro fica parado.
- **bohr_2_sem_radiacao.mp4**: `bohr.py sem_radiacao` — 17 s. Clássico centrado em (480, 540), Bohr em (1440, 540), r = 230 px. 3–4 s setas nos dois lados; 5–13 a esquerda irradia e cai, a direita continua igual; 13–17 parado.
- **bohr_3_orbitas_permitidas.mp4**: `bohr.py orbitas_permitidas` — 16 s. Centro (960, 540). 1–2 s surge o contínuo de órbitas; 1–7 o raio do elétron varia livremente; 7–8,6 morfismo para n = 1, 2, 3 (r = 50, 200, 450 px; topo de cada órbita em y = 490, 340, 90); 8,6–16 elétron em n = 2.
- **bohr_4_estabilidade.mp4**: `bohr.py estabilidade` — 14 s. Clássico em (480, 540) com r = 168 px; Bohr em (1440, 540) com órbitas r = 42, 168, 378 px e o elétron em n = 2. 3–10 s colapso à esquerda; 10–14 parado.
