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
- **bohr_5_orbitas_estacionarias.mp4**: `bohr.py estacionarias` — 19 s. Define órbita estacionária. Centro (960, 540): contínuo de órbitas finas + estacionárias n = 1, 2, 3 (r = 42, 168, 378; topo em y = 498, 372, 162). O elétron some (0,4 s), o quadro fica 0,2 s vazio e ele reaparece na órbita vizinha: n = 2 (0–4 s) → n = 3 (4,6–7,8) → n = 2 (8,4–11,4) → n = 1 (12–14,8) → n = 2 (15,4–19, parado). Sem emissão; o salto será explicado no trecho seguinte.
- **bohr_5a_argumento_circular.mp4**: `bohr.py argumento_circular` — 12,5 s. Continua do último quadro da 5 (mesmo ângulo do elétron em n = 2). 0–1 s: o resto esmaece para 45%; 1–1,8 s: marcas douradas no topo (960, 372) e na base (960, 708) de n = 2; 2–2,8 s: entra o arco dourado com seta, que acompanha o elétron (T = 2,4 s). Pulsos nas marcas: base em 3,7 / 6,1 / 8,5 / 10,9 s; topo em 4,9 / 7,3 / 9,7 / 12,1 s. Rótulos: "órbita especial" na base (primeiro pulso) e "não irradia" no topo.
- **bohr_6_momento_angular.mp4**: `bohr.py momento_angular` — 18 s. Átomo em perspectiva em (500, 650), vetor L vertical (110 px por ħ; ponta em y = 517, 407, 297 para n = 1, 2, 3). Gráfico r × L com origem em (1130, 880): ticks de L em x = 1320, 1510, 1700; ticks de r (1, 4, 9 a₀) em y = 818, 632, 322; pontos em (1320, 818), (1510, 632), (1700, 322). 1–7 s fase clássica (L e r contínuos, curva r ∝ L²); 7–8,6 quantização (ticks, curva tracejada, pontos); estados em crossfade: n = 2 (8,6–11), n = 1 (11–13,2), n = 3 (13,2–15,4), n = 2 (15,4–18, parado).
- Reaproveitamento no trecho do 2º postulado: `bohr_3` (órbitas selecionadas), `bohr_2` ("remendo" sem justificativa), `bohr_4` (estados estacionários que não irradiam).
- **bohr_7_transicoes.mp4**: `bohr.py transicoes` — 14,1 s (versão com brilho). Começa com o visual da 5 (elétron em n = 2 no ângulo final da 5) e, de 0,3 a 1,5 s, o contínuo some e as órbitas n = 1, 2, 3 ficam sólidas nas cores por nível (r = 42, 168, 378; centro em (960, 540)). Fóton de 656 nm entra pela esquerda (~3,4 s) e chega em (792, 540) em 5,5 s: implosão, o elétron reaparece em n = 3 (5,8 s), que pulsa em vermelho. 5,8–9,8 s em n = 3, sem emissão. 9,2–9,8 s: antecipação; 9,8 s: estouro em (1338, 540), um fóton igual sai para a direita e o elétron reaparece em n = 2 (10,1 s). 10,1–14,1 s parado em n = 2.
- **bohr_8_delta_E.mp4**: `bohr.py delta_E` — 15 s (versão com brilho: emissão + absorção). Átomo em (480, 540), órbitas n = 2..5 (r = 64, 144, 256, 400; r₁ = 16 px). Diagrama Eₙ = −13,6/n² eV a 255 px/eV, níveis de x = 1080 a 1660: E = 0 em y = 120 (tracejado), n = 5: 259, n = 4: 337, n = 3: 505, n = 2: 987. Órbita e nível de mesmo n com a mesma cor (`COR_NIVEL`). Elétron no diagrama em x = 1350. 0,2–2 s: órbitas e níveis se desenham; 1,8 s: elétron em n = 3. **Emissão 3→2**: 3,0–3,6 s antecipação em vermelho; 3,6 s estouro e fóton de 656 nm saindo para cima à esquerda; seta vermelha em x = 1270 desce até 4,1 s e solta um fóton ondulado para a esquerda; elétron em n = 2. **Absorção 2→4**: fóton de 486 nm vem de baixo à esquerda e chega ao elétron em 8,1 s (implosão); no diagrama, o fóton ondulado chega pela direita à seta em x = 1430, que sobe de n = 2 a n = 4 até 8,6 s; elétron em n = 4. 8,6–15 s: parado, com as duas setas.
- **Versões com brilho de 1–6, 5a e 7** (`cenas/04_bohr/bohr_brilho.py`, que herda de `bohr.py`): mesma geometria, mesmos tempos e mesmas âncoras das versões acima; só muda o visual. Render: `.venv/bin/python cenas/04_bohr/bohr_brilho.py <modo> renders/04_bohr/<arquivo>.mp4`.
  - `bohr_1_colapso_brilho.mp4` (`colapso`, 17 s): frentes com halo; de 5 s até o choque, o elétron acende em teal (mais forte quanto menor o raio); seta da aceleração com brilho; 13,0 s: estouro teal no núcleo (960, 540).
  - `bohr_2_sem_radiacao_brilho.mp4` (`sem_radiacao`, 17 s): até 5 s, os dois lados iguais (órbita pontilhada); de 5,0 a 6,2 s, a órbita da direita (1440, 540; r = 230) vira estacionária (sólida, cor de n = 2) e pulsa em ~6,2 s.
  - `bohr_3_orbitas_permitidas_brilho.mp4` (`orbitas_permitidas`, 16 s): de 7,0 a 8,6 s, as órbitas n = 1, 2, 3 se desenham sólidas e coloridas (início em 7,0 / 7,2 / 7,4 s, 1,2 s cada), cada uma com um pulso ao fechar.
  - `bohr_4_estabilidade_brilho.mp4` (`estabilidade`, 14 s): clássico como na 1; Bohr com n = 1, 2, 3 sólidas.
  - `bohr_5_orbitas_estacionarias_brilho.mp4` (`estacionarias`, 19 s): estacionárias sólidas e coloridas sobre o contínuo fino; o elétron reaparece com brilho suave na cor da órbita (sem estouro: não há fóton).
  - `bohr_5a_argumento_circular_brilho.mp4` (`argumento_circular`, 12,5 s): marcas e arco dourados com halo; os pulsos ganham brilho dourado.
  - `bohr_6_momento_angular_brilho.mp4` (`momento_angular`, 18 s): órbitas sólidas em perspectiva (a ocupada mais forte); vetor L com brilho, na cor do n ocupado; pontos e guias do gráfico na cor de cada n.
  - `bohr_6_momento_angular_brilho_rotulos.mp4` (`momento_angular_rotulos`, 18 s): a mesma cena com texto (exceção pedida pelo Eudão). Rótulos em Avenir Next navy: *L* (46 px) em (1830, 880) e *r* em (1130, 202), a partir de 0 s; ticks (34 px), a partir de 7 s: *ħ*, 2*ħ*, 3*ħ* em y = 924 (x = 1320, 1510, 1700) e *a*₀, 4*a*₀, 9*a*₀ alinhados à direita em x = 1104 (y = 818, 632, 322).
  - `bohr_7_transicoes_brilho.mp4` (`transicoes`, 14,1 s): a 7 abrindo do último quadro da 5 com brilho (órbitas já sólidas; de 0,3 a 1,5 s só o contínuo some) e com o rastro completo no quadro 0. O resto é igual à `bohr_7`.
- **Ressalvas de rigor (tema 04):**
  - Versões com brilho: o brilho teal do elétron na espiral codifica a potência irradiada, comprimida (a real ∝ r⁻⁴).
  - Colapso clássico: real ~1,6×10⁻¹¹ s, aqui 8 s. Forma real: r ∝ (1 − t/τ)^{1/3}, ω ∝ r^{−3/2}. ~10 voltas (reais: milhões). Nos modos 1 e 2, a emissão "liga" em t = 5 s por narrativa.
  - Frentes: uma por volta (λ = c·T). A velocidade na tela é ilustrativa; o λ real é ~137 × 2πr. Opacidade comprimida (real ∝ r⁻⁴). Anéis concêntricos, quando o campo real de dipolo girante é espiral.
  - Raios: r ∝ n². Períodos: T ∝ n³. Núcleo ~10⁴× maior que o real.
  - O raio do elétron variando nos modos 3 e 6 é ilustração de "qualquer valor permitido", não um processo físico.
  - Trocas de órbita sem fóton (5, 5a, 6) são estados possíveis, não saltos. Os saltos com fóton (7, 8) são instantâneos: o modelo não descreve o "durante".
  - 7 e 8: energias e λ reais do hidrogênio (656 nm = 1,89 eV; 486 nm = 2,55 eV), diagrama a 255 px/eV. n = 1 omitido na 8 (cairia em y ≈ 3600 no diagrama e dentro do núcleo no átomo). Direção dos fótons escolhida para áreas livres do quadro.
  - Equações para a edição em `renders/04_bohr/equacoes/` (`ferramentas/equacao.py`).

## 04b — Bohr quantitativo (equações DENTRO do vídeo; `cenas/04_bohr/bohr_quant.py`; piloto, aguardando aprovação)
Equações tipografadas com `estilo.tipo` (Avenir Next Medium, cinza `#6c6c6c` como as equações da edição, π da Helvetica Neue Medium; 80 px na principal, 52 px nos rótulos). O eixo das equações é o meio do "=".
- `bohr_9_raios.mp4` (`raios`, 10 s), com centro em (960, 540), órbitas n = 1, 2, 3 (r = 50, 200, 450 px) e o elétron em n = 2:
  - 0,2–1,8 s: as órbitas se desenham. A partir de 1,0 s o elétron gira em n = 2.
  - r₁ cresce de 2,0 a 2,8 s (ponta em (935, 497)), r₂ de 3,4 a 4,4 s (ponta em (1101, 399)) e r₃ de 5,0 a 6,3 s (ponta em (1383, 694)). Cada órbita pulsa quando o raio a toca.
  - Rótulos (52 px, cinza), cada um ~0,1 s depois de o raio chegar: r₁ em (878, 474), r₂ em (1022, 425), r₃ em (1278, 615).
  - Quadro parado de 6,3 a 10 s.
- `bohr_9_raios_sem_rotulos.mp4` (`raios_sem_rotulos`): a mesma cena, sem os rótulos.
- `bohr_10_forca.mp4` (`forca`, 15 s), com o átomo em (500, 540), uma órbita genérica pontilhada de r = 280 e o elétron girando (T ≈ 5 s):
  - Setas no átomo (as equações ficam todas cinza). 1,2 s: F, dourado, aponta para o núcleo. 2,2 s: v, teal, tangente. 3,2 s: r, navy e fixo, para baixo e à esquerda (meio em (385, 620)).
  - 4,2–4,9 s: entra "F = ma", com eixo em (1420, 370) e caixa de x 1293 a 1544, y 338 a 395; o F pulsa junto com a seta.
  - 5,6–7,0 s: F voa e vira (1/4πε₀)·e²/r² (centro em (1285, 642)). A seta F pulsa.
  - 7,3–8,3 s: entram o "=" e o m (o m voa da linha 1).
  - 8,6–10,0 s: a voa e vira v²/r (centro em (1656, 625)). Pulsam a seta v e o raio r.
  - 10,3–11,1 s: a linha 1 esmaece para ~38%. 11,4 s: a linha 2 inteira brilha. Quadro parado até 15 s.
  - A equação final ocupa x de 1142 a 1698 e y de 556 a 729, com eixo em (1420, 640).
- **Ressalvas de rigor (04b):**
  - Escala da 9: 50 px por a₀ (r₃ = 9a₀ = 450 px). Mostro 3 órbitas e não 4, porque a n = 4 (800 px) não cabe.
  - Na 9 o núcleo tem raio de 21 px ≈ 0,4a₀, ~10⁴× maior que o real. Por isso o r₁ visível tem só ~29 px.
  - 10: os vetores F e v estão em comprimentos ilustrativos, sem escala entre si. São usados os módulos, sem sinais vetoriais. A órbita é pontilhada porque ainda não foi quantizada.
