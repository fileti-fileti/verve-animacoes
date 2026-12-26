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

## 04b — Bohr quantitativo (equações DENTRO do vídeo; `cenas/04_bohr/bohr_quant.py`; 9 e 10 aprovadas)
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
- **`bohr_11_momento_raio.mp4` (`momento_raio`, 15 s): substitui a 11 e a 12 (pedido do Eudão: uma cadeia só, sem pausas).** O átomo fica em (480, 560), com órbita genérica de r = 250 e as setas F, v e r. A equação atual fica sempre centrada em (1420, 540); as anteriores sobem 210 px por passo e esmaecem (30%, depois 12%, depois somem).
  - 0,3 s: L = mvr = nħ. 1,5 s: v = nħ/(mr) (termos voam). 2,9 s: (1/4πε₀)e²/r² = mv²/r. 4,1 s: = m n²ħ²/(m²r³) (substituição).
  - 5,7 s: r = 4πε₀ħ²/(me²)·n². 7,1 s: r = ε₀h²/(πme²)·n². 8,5–9,7 s: **r = a₀n²** (104 px), sozinha no centro a partir de 9,6 s.
  - 9,8 s: "a₀ ≈ 52,9 pm" (52 px) em (1420, 665).
  - 10,1–12 s: nascem as órbitas a₀, 4a₀ e 9a₀ (45 px por a₀), com rótulos em (390, 515), (531, 452) e (762, 647); o a₀n² pulsa com cada uma. 12,1 s: o elétron reaparece em n = 2.
  - Setas: v pulsa em 2,5 s, F em 3,5 e 5,2 s, r em 6,7 s.
- Versões separadas, superadas pela de cima: `bohr_11_momento.mp4` (`momento`, 15 s). Átomo em perspectiva (centro (470, 650), r = 300, K = 0,30), n = 2:
  - 1,0 s entra r (navy, gira com o elétron); 1,8 s entra v (teal); 2,6 s entra L (navy, vertical, 95 px por ħ).
  - 3,4 s: "L = mvr", com o "=" em x = 1330 e y = 360 (a linha completa ocupa x de 1241 a 1706).
  - 3,0–5,4 s: a órbita "respira" (r contínuo; L ∝ √r acompanha).
  - 5,6 s: trava. Aparecem os ticks em ħ e 2ħ, e a órbita passa de pontilhada a sólida, com pulso.
  - 6,5 s: entra "= nħ".
  - 8,4–10,6 s: v, n, ħ, m e r voam para "v = nħ/(mr)", com eixo em y = 640 (x de 1243 a 1499).
  - 11,2 s a linha 1 esmaece; 11,8 s a linha 2 brilha.
- Versão separada, superada: `bohr_12_raio.mp4` (`raio`, 15,5 s). Átomo em (480, 560), escala de 45 px por a₀:
  - 0,6 e 1,1 s: no alto (52 px, y = 190), a força (x = 1250) e v = nħ/(mr) (x = 1700).
  - 2,2–4,6 s: elas viram "(1/4πε₀)e²/r² = m n²ħ²/(m²r³)", com eixo y = 420 (x de 1114 a 1764).
  - 5,4 s: "r = ε₀h²/(πme²)·n²" (y = 660, a partir de x = 1122); 6,8 s: o n² brilha.
  - 7,4–8,7 s: "= a₀n²" (a constante voa e vira a₀; o n² voa junto).
  - 9,4 s: "a₀ ≈ 52,9 pm" (52 px) em (1727, 825).
  - 9,4–12 s: a órbita genérica some; nascem a₀, 4a₀ e 9a₀ com raios, e os rótulos ficam em (390, 515), (531, 452) e (762, 647). A cada órbita, o a₀n² brilha.
  - 12,4 s: o elétron reaparece em n = 2.
- `bohr_13_estabilidade.mp4` (`estabilidade`, 21 s): de 0 a 14 s é igual à `bohr_4_estabilidade_brilho`.
  - 14,2 s: o elétron do painel direito sai de n = 2 e reaparece em n = 1 (14,8 s). 15,0 s: n = 2 e 3 esmaecem. 15,4 s: n = 1 pulsa. 15,6 s: cresce r₁.
  - 16,4 s: "n = 0 → r = 0" em (480, 990). 17,4 s: "n = 1 → r₁ = a₀" em (1440, 990), os dois em 52 px.
- `bohr_14_energia.mp4` (`energia`, 16,5 s). Átomo em (360, 540), r = 210, com v (teal) e r (navy). Barras com E = 0 em y = 520, colunas K, U e E em x = 740, 860 e 980:
  - 1,8 s: "E = ½mv²", eixo em (1470, 300). 2,6 s: a barra K sobe 110 px, e v e K pulsam.
  - 4,0 s: "− (1/4πε₀)e²/r". 4,8 s: a barra U desce 220 px, e r e U pulsam.
  - 6,6 s: o lembrete "mv² = (1/4πε₀)e²/r" (52 px) em (1470, 770).
  - 7,6–9,3 s: o resultado "E = −(1/8πε₀)e²/r", eixo em (1470, 530) (x de 1220 a 1715).
  - 7,8–10,8 s: na coluna E entra a cópia de U, a cópia de K pousa e as duas encolhem juntas; a sobra vira E, em navy, descendo 110 px. 10,8 s: guia pontilhada em y = 630.
  - 11,2 s: "E = −K = U/2" (52 px) em (1470, 950).
- `bohr_15_niveis.mp4` (`niveis`, 16,5 s). Átomo n = 1..4 em (420, 560), escala de 24 px por a₀. Diagrama de x 900 a 1160, com E = 0 em y = 150 e 60 px/eV: os níveis ficam em y = 966, 354, 241 e 201.
  - 1,0 e 1,4 s: "E = −(1/8πε₀)e²/r" em (1370, 190) e "r = a₀n²" em (1760, 190), os dois em 52 px.
  - 2,4–4,5 s: as duas viram "Eₙ = −(me⁴/8ε₀²h²)·1/n²", eixo em (1540, 450).
  - 5,2–7,0 s: "Eₙ = −13,6 eV/n²", eixo em (1540, 720) (x de 1274 a 1801).
  - 7,4, 8,6, 9,8 e 11,0 s: acendem os níveis n = 1, 2, 3 e 4, com a órbita e o 1/n² pulsando juntos. 8,0 s: ponto do elétron no nível 1.
  - 12,2 s: os níveis n = 5–9 aparecem fracos.
- **Ressalvas de rigor (04b):**
  - Escala da 9: 50 px por a₀ (r₃ = 9a₀ = 450 px). Mostro 3 órbitas e não 4, porque a n = 4 (800 px) não cabe.
  - Na 9 o núcleo tem raio de 21 px ≈ 0,4a₀, ~10⁴× maior que o real. Por isso o r₁ visível tem só ~29 px.
  - 10: os vetores F e v estão em comprimentos ilustrativos, sem escala entre si. São usados os módulos, sem sinais vetoriais. A órbita é pontilhada porque ainda não foi quantizada.
  - 11: a "respiração" da órbita é ilustração de L contínuo (L ∝ √r numa órbita circular), não um processo físico. Os comprimentos de v e r são ilustrativos.
  - 12: 45 px por a₀; o n = 1 (45 px) fica quase colado no núcleo, que está ~10⁴× maior que o real.
  - 13: o período em n = 1 foi esticado para 0,6 s (pela escala da 4 seria 0,2 s, o que piscaria). "n = 0 → r = 0" é o limite formal de r = a₀n².
  - 14: proporções exatas (teorema do virial para órbita coulombiana circular: U = −2K, E = −K). A escala absoluta em px é arbitrária.
  - 15: as energias estão em escala real (60 px/eV, e não 255, para o n = 1 caber). O raio do núcleo foi reduzido para 10 px, para n = 1 (24 px) caber. O período de n = 1 é 1,2 s (ilustrativo). Os níveis 5–9 estão em escala; n → ∞ tende a E = 0.

## 04c — Bohr e o espectro do H (equações e rótulos DENTRO do vídeo; `cenas/04_bohr/bohr_espectro.py`)
- `bohr_17_atomo_h.mp4` (`atomo_h`, 10 s). Núcleo em (960, 540) e órbita n = 1 (navy, r = 230) com o elétron (T = 8 s, ilustrativo).
  - 0,4–1,6 s: a órbita se desenha. 1,4 s: entra o elétron.
  - 2,4 s: o núcleo pulsa e entra "núcleo" (52 px) em (960, 618). 3,4 s: o elétron pulsa e entra "elétron", que viaja junto com ele, do lado de fora da órbita.
  - 7,0–7,8 s: os rótulos somem. Quadro parado até 10 s.
- `bohr_18_formula.mp4` (`formula`, 14,5 s). Átomo da 15 (n = 1..4, em (420, 560)). Cadeia centrada em (1420, 540): as anteriores sobem 210 px e somem.
  - 0,6–1,2 s: o elétron em n = 3 acende. 1,2 s: estouro e o fóton de 656 nm sai para cima e à esquerda. 1,5 s: o elétron reaparece em n = 2.
  - 1,8 s: "Eᵢ − E_f = hf". 2,5 s: Eᵢ e a órbita 3 pulsam; 2,9 s: E_f e a órbita 2 pulsam.
  - 3,4 s: f vira c/λ. 4,9 s: "1/λ = (Eᵢ − E_f)/(hc)".
  - 6,1 s: o lembrete "Eₙ = −(me⁴/8ε₀²h²)·1/n²" (52 px) aparece em (1420, 830).
  - 6,9 s: "1/λ = (me⁴/8ε₀²h³c)(1/n_f² − 1/nᵢ²)". E_f vira 1/n_f² e Eᵢ vira −1/nᵢ² (trocam de lado, porque Eₙ < 0). 7,4 s: o lembrete brilha. 8,4–8,5 s: os termos e as órbitas 2 e 3 pulsam.
  - 8,9 s: **"1/λ = R(1/n_f² − 1/nᵢ²)"** (100 px), que brilha em 10,3 s. 10,2 s: as outras somem.
  - 10,7 s: "R = me⁴/(8ε₀²h³c) ≈ 1,097 × 10⁷ m⁻¹" (52 px) em (1420, 755). Quadro parado até 14,5 s.
- `bohr_19_balmer.mp4` (`balmer`, 24 s).
  - Layout:
    - Níveis n = 2..∞ de x 110 a 560, com E = 0 em y = 140 e escala de 230 px/eV. Os níveis n = 2, 3, 4, 5 e 6 ficam em y = 922, 488, 336, 265 e 227; o n = 1 fica fora do quadro.
    - Espectro com λ linear (x = 720 + 3,5·(λ − 360 nm)): faixa observada em y 200–320 e faixa prevista por Bohr em y 380–500.
    - Linhas visíveis: 656 nm em x = 1757, 486 em 1161, 434 em 979 e 410 em 896. As UV (n = 7..12) ficam em cinza claro, perto de x ≈ 790–850; o limite da série (365 nm) fica em x = 736.
  - 0,2–1,8 s: os níveis se desenham. 2,0–3,3 s: entram as linhas observadas, já com a faixa de cor.
  - 3,4 s: "1/λ = R(1/n_f² − 1/nᵢ²)" em (1280, 780). 4,6 s: n_f vira 2.
  - Cada linha n = 3, 4, 5 e 6 começa em 6, 9, 12 e 15 s:
    - T: nᵢ vira o número.
    - T + 0,5 s: a seta desce de n para 2.
    - T + 1,0 s: o fóton sai.
    - Chegadas em 8,6, 10,9, 13,6 e 16,5 s: a linha prevista nasce com estouro, a guia pontilhada desce até a observada e ela pulsa (+0,5 s).
    - Chegada + 0,3 s: "λ = 656 nm" (486, 434, 410) em (1280, 915).
  - 18,4 s: nᵢ volta a ser geral. 18,9–19,7 s: as linhas UV n = 7..12 aparecem em sequência, cada uma com a sua guia.
  - 20,8 s: a equação brilha. Quadro parado até 24 s.
- **Ressalvas de rigor (04c):**
  - 17: o raio da órbita e o tamanho do núcleo são ilustrativos (o núcleo real é ~10⁵ vezes menor que a órbita).
  - 18: R = me⁴/(8ε₀²h³c) é a R∞ (núcleo infinitamente pesado). Com a massa reduzida, R_H = 1,0968×10⁷ m⁻¹, 0,05% menor.
  - 19: as linhas previstas usam R∞ (vácuo) e as observadas usam os valores do NIST (no ar). A diferença (~0,2–0,4 nm, ≈ 1 px) é invisível na escala. As energias estão em escala real (230 px/eV). A cor é `wl_rgb(λ)`: 486 nm sai ciano e não verde.
- `bohr_19b_balmer_n1.mp4` (`balmer_n1`, 24 s): **substitui a 19**, que deixava o n = 1 fora do quadro e fazia o n = 2 parecer o fundamental.
  - Tempos iguais aos da 19; as chegadas dos fótons são em 8,6, 10,9, 13,6 e 16,5 s.
  - Níveis em escala real de 63 px/eV, com E = 0 em y = 130 e os níveis n = 1..6 em y = 987, 344, 225, 184, 164 e 154. As setas descem até o n = 2, e o vão até o n = 1 fica à vista.
  - Faixa prevista em y 400–520, em cima; o fóton pousa no topo e a linha cresce para baixo. Faixa observada em y 580–700, embaixo. Os x das linhas são os da 19.
  - Equação com eixo em (1230, 870) e "λ = … nm" em (1740, 870).
- `bohr_19c_balmer_orbitas.mp4` (`balmer_orbitas`, 24 s): a 19b com um **setor do átomo** no lugar das barras de nível.
  - Átomo: núcleo em (60, 540) e arcos das órbitas n = 1..6 (±50°), com r = a₀n² a 17 px por a₀ (r = 17, 68, 153, 272, 425, 612 px).
  - Setas radiais de n até a órbita 2, em leque (48°, 32°, 17°, 3°). As setas partem de (162, 426), (291, 396), (466, 416) e (671, 508).
  - Espectro: faixa prevista em y 560–680, em cima, e observada em y 740–860, embaixo. Equação com eixo em (1230, 210) e "λ = … nm" em (1740, 210).
  - Tempos iguais aos da 19b; as chegadas dos fótons são em 8,7, 11,0, 13,7 e 16,5 s.
  - Pontas inferiores dos arcos, para rótulos "n = …" (com uns 30 px a mais em y): n = 1 (71, 553), 2 (104, 592), 3 (158, 657), 4 (235, 748), 5 (333, 866), 6 (453, 1009).
  - Ressalva: r ∝ n² em escala real, por isso n ≥ 7 (r ≥ 833 px) não cabe e as linhas UV aparecem só no espectro. O núcleo foi reduzido para 8 px.
- `bohr_20_series.mp4` (`series`, 22 s): as séries de Lyman a Humphrey.
  - **Níveis:** n = 1..8 de x 140 a 1800, em **escala logarítmica de |E|** (y ∝ log n). Os níveis ficam em y = 800, 570, 435, 340, 266, 205, 154 e 110.
  - **Colunas:** cada série é um feixe de setas (de nᵢ = n_f+1..8 até n_f), centrado em x = 250 (Lyman), 540 (Balmer), 830 (Paschen), 1110 (Brackett), 1380 (Pfund) e 1640 (Humphrey).
  - **Espectro:** faixa em y 895–995, com λ logarítmico de 85 nm a 13 µm e arco-íris só no visível (x 634–836).
    - Linhas por série (x de n = 8 a nᵢ = n_f+1): Lyman 168–258 (93–122 nm); Balmer 642–814 (389–656 nm); Paschen 938–1161 (954–1875 nm).
    - Continuação: Brackett 1173–1415 (1,94–4,05 µm); Pfund 1389–1617 (3,7–7,5 µm); Humphrey 1618–1783 (7,5–12,4 µm).
  - **Cores:** Balmer usa a cor real do λ (n = 7, 8 em cinza claro); Lyman é cinza-azulado (UV); Paschen, Brackett, Pfund e Humphrey ficam em vinho, ferrugem, dourado e marrom (IV).
  - 0,2–1,8 s: os níveis se desenham. 1,0–2,0 s: entra a faixa.
  - Feixes (as setas descem em 0,7 s; na chegada, o nível de destino pulsa e as linhas acendem): Balmer 2,4 s, Paschen 4,6 s, Lyman 6,8 s, Brackett 9,0 s, Pfund 11,0 s e Humphrey 13,0 s.
  - Destaques: 15,4 s Balmer e o trecho visível; 16,6 s Lyman; 17,8 s as quatro do infravermelho. Quadro parado até 22 s.
  - Ressalvas:
    - Escala log de |E| (em escala linear, n = 4..8 caberiam em ~40 px e as setas de Brackett, Pfund e Humphrey teriam ~5–10 px). A ordem e a compressão para cima são preservadas.
    - λ calculados com R∞, de n = 8 para baixo; os limites das séries não aparecem.
    - As cores fora do visível são convencionais.
- `bohr_20b_series_rotulos.mp4` (`series_rotulos`, 22 s): a 20 **sem a faixa de espectro**, no formato das figuras clássicas.
  - Níveis de x 300 a 1620, em escala log de |E|, em y = 960, 680, 516, 400, 310, 236, 174 e 120 (n = 1..8).
  - Rótulos (Avenir, cinza, entram com os níveis em 0,6–1,7 s): Eₙ à esquerda (36 px, alinhados à direita em x = 272) e "n = …" à direita (x = 1648).
  - Colunas em x = 400, 610, 830, 1050, 1250 e 1480. Os feixes e os destaques têm os mesmos tempos da 20.
  - "série de …" (34 px) entra junto com a chegada de cada feixe, logo abaixo do nível de chegada, e brilha nos destaques: Balmer 15,4 s, Lyman 16,6 s, as quatro do IV 17,8 s.

## 05 — Bohr–Sommerfeld, Zeeman e Stark (rótulos DENTRO do vídeo, Avenir #6c6c6c; `cenas/05_sommerfeld/`)
Escalas não reais, por clareza: a = 80·n px (real: ∝ n²), T ∝ a^1,5 na escala do desenho, precessão de 60°/volta para k = 1 (∝ 1/k²; real ~10⁻⁴ rad). Desdobramentos Zeeman/Stark ampliados (reais: ~0,02 nm no Zeeman a 1 T; ~0,1–2 nm no Stark do H).

### bs_21_orbitas (26 s) — `sommerfeld.py orbitas`
| t (s) | evento |
|---|---|
| 0–1,6 | círculos n = 1, 2, 3 (a, 2a, 3a) + núcleo em (960, 540); rótulos "n = 1/2/3" em coluna acima do núcleo |
| 1,4–6 | elétrons em órbita circular (Bohr) |
| 6,0–7,8 | cópia do círculo n = 2 se achata em elipse k = 1 (mesmo a, núcleo no foco, apogeu à direita) |
| 8,6–10,4 | n = 3, k = 2 (apogeu para baixo) |
| 11,2–13,0 | n = 3, k = 1 (apogeu à esquerda, até x ≈ 494) |
| 15–15,8 | rótulos somem |
| 15,5–26 | precessão + relógio acelerando até 3×: rosetas finas acumulam; quadro cada vez mais emaranhado |

### bs_21b_helio (18 s) — `sommerfeld.py helio`
Hidrogênio (centro 480, 560): 1 elétron, elipse n = 2/k = 1 precessionando → roseta regular. Hélio (1440, 560): núcleo Z = 2, 2 elétrons, problema de 3 corpos clássico integrado de verdade (Verlet, suavização 0,03 bohr) → emaranhado irregular. Títulos em y = 92 e 148. Elétrons andam a partir de 1,2 s.

### bs_22_zeeman (16 s) — `zeeman_stark.py zeeman`
| t (s) | evento |
|---|---|
| 0–2,4 | títulos; níveis (Cd ¹D₂/¹P₁ à esquerda; Na ²P3/2, ²P½, ²S½ à direita); uma seta por linha; faixas "previsto"/"observado" com uma linha cada; "B = 0" em (960, 425) |
| 3,2–5,6 | "B ≠ 0"; níveis se abrem (2J + 1 subníveis, espaçamento ∝ g); linhas se separam ∝ B |
| 6,2–7,8 | Cd: 9 setas em 3 grupos de mesmo comprimento, alinhados com as 3 linhas |
| 8,2 | ✓ (previsto = observado) |
| 9,2–11,0 | Na: 6 setas (D2) + 4 (D1), alinhadas com as linhas observadas |
| 11,6 | ✗ (previsto 3 + 3, observado 6 + 4) |

### bs_23_zeeman_stark (12 s, refeita: qualitativa) + figura 3840×2160 — `zeeman_stark.py zeeman_stark` / `figura`
Colunas Zeeman (ímã N/S, centro x = 480) × Stark (placas + / −, x = 1440), fonte de gás em y = 315. Em cada coluna, as faixas "previsto" (y = 610) e "observado" (y = 745) têm duas linhas genéricas: A vermelha (x = 430 / 1390) e B azul (x = 730 / 1690). Padrões ilustrativos, sem números nem elementos.
| t (s) | evento |
|---|---|
| 0–1,5 | títulos, aparelhos, gás brilhando |
| 1,4–2,2 | faixas e rótulos; uma linha A e uma B em cada faixa |
| 3,0–5,3 | linhas de campo se desenham; as linhas se abrem |
| 6,0 / 6,6 | Zeeman: ✓ sob A (previsto = observado), ✗ sob B (em y = 872) |
| 7,2 / 7,8 | Stark: ✓ sob A, ✗ sob B |
| 8,3–12 | quadro parado |

### bs_24_saltos (22 s) — `saltos.py` (sem texto)
Três átomos de H idênticos, centros (320 / 960 / 1600, 545), órbitas n = 1–4 com r = 65·n. Fótons: UV (Lyman) #55657d, Hβ/Hα em wl_rgb, IV (Paschen) #a3323f.
| t (s) | evento |
|---|---|
| 0–1 | átomos aparecem; elétrons em n = 1, em sincronia |
| 2,0 | os três absorvem fótons idênticos (1 → 4) |
| 3,1 | átomo 1: 4 → 1 |
| 4,1 / 6,1 | átomo 3: 4 → 3, depois 3 → 1 |
| 8,6 / 11,1 | átomo 2: 4 → 2 (Hβ), depois 2 → 1 |
| 12,0 | os três absorvem de novo (1 → 4) |
| 13,2 / 16,8 | átomo 2: 4 → 3, depois 3 → 1 |
| 14,5 | átomo 1: 4 → 1 |
| 16,9 / 19,3 | átomo 3: 4 → 2 (Hβ), depois 2 → 1 |
| 19,6–22 | quadro parado (elétrons girando em n = 1) |

## 00 — Artes (estáticas e vinhetas; `cenas/00_artes/`, `cenas/05_sommerfeld/arte_rutherford_bohr.py`)
### arte_rutherford_bohr.png (1920×1080) — `.venv/bin/python cenas/05_sommerfeld/arte_rutherford_bohr.py renders/05_sommerfeld/arte_rutherford_bohr.png`
Retratos em círculo (R = 255) em duotom navy → branco: Rutherford (560, 430), Bohr (1360, 430), filete dourado. Rutherford: α em hipérboles de Coulomb reais em torno do retrato (d = 80 px, b = ±250–360 px). Bohr: órbitas estacionárias n = 1–3 (COR_NIVEL) + elétron. Nomes em Avenir navy 58 (y = 900), títulos em cinza 38 (y = 990): "pai da física nuclear" / "pai da física atômica". Fotos: `referencias/rutherford_bohr_fotos.png`.

### mosaico_thumbs (8 s, + PNG) — `.venv/bin/python cenas/00_artes/mosaico_thumbs.py renders/00_artes/mosaico_thumbs.mp4` (ou `.png`)
Grade 3×3 de tiles 16:9 (544×306, gap 28) sobre grafite #292826 com vinheta; centro = losango VERVE recortado do thumb 1. Ordem por linha = `referencias/thumbs/thumb_01..08.png`.
| t (s) | evento |
|---|---|
| 0,15 | cartão da marca |
| 0,5–2,8 | 8 tiles entram em sequência (sobem 24 px, fade, 96 → 100%) |
| 2,8–8 | parado, com aproximação lenta de 2% |
Versão com alfa: `mosaico_thumbs_alfa.mov` (ProRes 4444, ~500 MB), com `--alfa`: sem fundo e com o centro vazio para texto. Célula central: (X0 + 572, Y0 + 334) a (+544, +306) → retângulo x 688–1232, y 387–693, centro (960, 540) (os mesmos tempos; o zoom de 2% também vale para o centro).

### velha_teoria_quantica.png (3840×2160, fundo transparente) — `.venv/bin/python cenas/00_artes/velha_teoria_quantica.py renders/00_artes/velha_teoria_quantica.png` (`--prev` = 1920×1080)
Planck (corpo negro real + Rayleigh–Jeans), Einstein (fotoelétrico), Bohr (r ∝ n², 3→2 a 656 nm), Sommerfeld (n = 3, k = 1, 2, 3). E = nhf e L = nħ; guias convergem num "?" dourado (960, 985). Linha do tempo ordinal (não proporcional aos anos).

### sommerfeld_alunos (16 s) — `.venv/bin/python cenas/00_artes/sommerfeld_alunos.py renders/00_artes/sommerfeld_alunos.mp4`
| t (s) | evento |
|---|---|
| 0,0–2,2 | Sommerfeld (960, 345; R 190) surge, aro se fecha, rosetas tênues; rótulos "ARNOLD SOMMERFELD / 1918 · 49 ANOS" |
| 3,0–4,6 | Pauli entra pela esquerda (vem de Viena), assenta em (440, 640); "1918 · 18 ANOS" |
| 4,8–5,8 | laço dourado Sommerfeld → Pauli; pulso |
| 7,0–8,4 | Heisenberg surge em (1480, 640); "1920 · 18 ANOS" |
| 8,6–9,6 | laço Sommerfeld → Heisenberg; pulso |
| 10,6–12,4 | pulso de luz corre pelos laços até os alunos; aros brilham |
| 12,4–16 | quadro parado |
Idades: nascimentos 5/12/1868, 25/4/1900, 5/12/1901; entrada em Munique no outono de 1918 (Pauli) e de 1920 (Heisenberg).

### thumb_quarto_numero.png (3200×1120, transparente, recortado justo) — `.venv/bin/python cenas/00_artes/thumb_quarto_numero.py renders/00_artes/thumb_quarto_numero.png` (`--prev` = escala 1)
Elemento da thumbnail do vídeo 09 ("Pauli e o enigmático quarto número quântico"), para a área amarela: casas n, ℓ, m_ℓ (brancas, borda e símbolos navy, `estilo.tipo` 205) + 4ª casa maior em laranja Verve #dc7545 com "?" branco. Posição testada na thumb: largura ≈ 42% da thumb, canto superior esquerdo em ≈ (28%, 34%); o "?" na linha do olhar do Pauli. Sem ↑↓ (em 1924 o 4º número não era o spin) e sem dourado (some no amarelo).

## 06 — Pauli, exclusão e spin (vídeo 09; texto em `docs/textos/09_pauli.txt`; `cenas/06_pauli/`)
### Seção "Elétrons em órbitas elípticas": além de Balmer e linhas duplas — `estrutura_fina.py` (sem texto; a 02 emenda direto na 03)
- **pauli_01_h_x_complexo (21 s)** — `.venv/bin/python cenas/06_pauli/estrutura_fina.py complexo renders/06_pauli/pauli_01_h_x_complexo.mp4`: 0–1,2 H (átomo + faixas observada 190–280 / prevista 310–400); 1–2,2 linhas observadas; 3,2/4,2/5,2/6,2 Bohr prevê Hα–Hδ (átomo pulsa, linha + guia); 7,2–8,3 UV; 9,0 ✓ (1835, 295). 10,4 átomo de 10 elétrons (neônio, sem nome) + faixas 680–770 / 800–890; 11,4–13 linhas densas; 13,8 e 14,6 o átomo pulsa e nada nasce; 15,6 ✗ (1835, 785); parado até 21.
- **pauli_02_lupa_halfa (20 s)** — `.venv/bin/python cenas/06_pauli/estrutura_fina.py lupa renders/06_pauli/pauli_02_lupa_halfa.mp4`: 0–2,2 faixa de Balmer (y 760–870); 3,6 círculo na Hα (1527, 815); 4,6 tangentes + detalhe (centro 900, 350; r 250); 7,2–13,2 zoom contínuo (1000×; final 640 px/cm⁻¹ ≈ 13 000 px/nm ≈ 2700× a faixa): uma linha vira duas; 13,8 e 15,2 pulsos nos picos; parado até 20.
- **pauli_03_dubleto (22 s)** — `.venv/bin/python cenas/06_pauli/estrutura_fina.py dubleto renders/06_pauli/pauli_03_dubleto.mp4` (substitui a `desdobra`, achada confusa): 0–1 último quadro da p02; 1–2 faixa, círculo e tangentes somem; 1,6–4,0 o detalhe desce e vira a janela observada (direita, centro 1360, 850; 560×190), mesmo perfil; 4,4 janela esquerda (560, 850); 4,6 níveis da esquerda (n = 3 y 170, n = 2 y 560; x 310–810); 6,2 seta de Bohr -> um pico (6,8); 7,8 níveis da direita (x 1110–1610); 9,0 pulso; 9,2–10,8 o n = 2 se abre (y 530 e 590); 11,2 seta curta -> pico direito (forte); 12,8 seta longa -> pico esquerdo (fraco); 14,6 pulso conjunto; parado até 22. Ponte para a próxima cena: subnível de cima = círculo (k = 2), de baixo = elipse (k = 1); espaço livre à direita (x > 1650) para os ícones das órbitas.
- Física: ΔE(n,k) = −α²R/n⁴(n/k − 3/4); componentes +0,402/+0,073/−0,071 cm⁻¹; Doppler 300 K FWHM 0,19 cm⁻¹; separação ~0,33 cm⁻¹ = 0,014 nm. Intensidades 0,65/1/0,15 ilustrativas. Na p03 o desdobramento do n = 2 é qualitativo (simétrico, exagero ~10⁴; na real os dois subníveis ficam abaixo do de Bohr) e o pequeno desdobramento do n = 3 foi omitido.

### Seção "Elétrons em órbitas elípticas", 2º parágrafo: a ideia de Bohr — `elipses.py` (sem texto; p03 → p04 → p06 → p07 emendam; a p05 é avulsa)
- **pauli_04_circ_elipse (22 s)** — `.venv/bin/python cenas/06_pauli/elipses.py circ_elipse renders/06_pauli/pauli_04_circ_elipse.mp4`: 0–1 último quadro da p03; 1–2 a metade de Bohr sai; 2,2 núcleo (650, 480); 2,6 órbita circular n = 2 (r 200); 3,6 elétron; 4,6 pulso círculo + subnível de cima (y 530) + seta e pico direito; 7,0–8,8 cópia achata na elipse k = 1 (mesmo a, núcleo no foco; centro 477, 480); 9,2 elétron -> elipse; 10,6 pulso elipse + subnível de baixo (y 590) + pico esquerdo; 14,0 elétron -> círculo; 15,4 pulso de cima; parado até 22.
- **pauli_05_relatividade (24 s)** — `elipses.py relatividade`: lado a lado (filete x 960): círculo (520, 430, r 230) × elipse de mesmo a (núcleo 1201, 430; periélio à esquerda); 1,4 elétrons (mesmo período 5 s, Kepler real: 3,7× mais rápido no periélio); 3,0 níveis (y 860, x 370–670 e 1250–1550) na mesma altura, sobre a referência tracejada; 4,6 pulso (mesma energia); 8,0 "relatividade liga": brilho dourado ∝ v² (forte no periélio, t ≈ 12,5/17,5/22,5); 11–13,4 níveis descem: círculo 12 px, elipse 60 px (1 : 5 real); 13,8 pulso dourado; parado até 24.
- **pauli_06_duas_linhas (18 s)** — `elipses.py duas_linhas`: abre no último quadro da p04; 1,0 setas esmaecem; 2,6 seta do círculo refaz -> subnível de cima, círculo e pico direito pulsam (3,2); 4,8 elétron -> elipse; 7,4 seta da elipse -> subnível de baixo, elipse e pico esquerdo pulsam (8,0); 10,4 pulso conjunto; parado até 18.
- **pauli_07_qual_elipse (24 s)** — `elipses.py qual_elipse`: abre no último quadro da p06; 1,0 setas esmaecem; 2,2–6,2 nove elipses fantasmas (k 1 → 1,9), cada uma com seu nível entre os subníveis e sua seta (leque); 6,8 previsão tracejada na janela: banda única entre os dois picos; 8,6 ✗ (1760, 850); 11–12,2 fantasmas, previsão e ✗ somem; 12,4 em diante a elipse "respira" (k 1 ± 0,45, período 4 s), forma indeterminada; até 24.
- Física: mesmo n -> mesmo a -> mesma energia e período sem relatividade (degenerescência que a relatividade quebra). Real: v/c ≈ 0,004 (círculo) e ≈ 0,014 (periélio da elipse); a correção é ~10⁻⁵ da energia, então o brilho e a queda dos níveis são exagerados (só a razão 1 : 5 é real). Na p07, k < 1 omitido por clareza (elipses ainda mais excêntricas cairiam abaixo do subnível de baixo).
- **pauli_08_quantiza_k (32 s)** — `elipses.py quantiza_k` (Sommerfeld: elipticidade quantizada; emenda na p07): 0–1 último quadro da p07; 1–2,2 lado direito sai; 2,4 guias pontilhadas nas alturas permitidas do semieixo menor (b = a·k/n; k = 1 em y 380, k = 2 em y 280) + semieixos dourados (elipse e círculo); 2,4–8 a elipse respira e o semieixo passa por alturas proibidas; 8–9,6 amortece e trava em k = 1 (pulso dourado em 9,6); 10,2 pulso k = 1, 11,4 pulso k = 2; 13,4–15,4 guias somem e a n = 2 vai para o painel do meio (núcleo 781, 540; a 140); 15,6 n = 1 (340, 540; a 70); 16,4 n = 3 (1439, 540; a 210); 17,6 e 19,6 cópias achatam em k = 2 e k = 1; 21,4 escada de semieixos; 23,4/24,8/26,2 pulsos de todos os k = 1, depois k = 2, depois k = 3; parado até 32.
- Física p08: b/a = k/n, k = 1..n (Sommerfeld 1916); escala a ∝ n (real ∝ n²), como na bs_21; períodos T ∝ a^1,5 na escala do desenho. Na n = 3, k = 1: e = 0,94, periélio a 12 px do núcleo (real). Nenhum ΔE mostrado aqui (a ligação com a linha dupla fica na narração ou na p06).

### Seção "Elétrons em órbitas elípticas": campos externos (Stark e Zeeman) — `campos.py` (sem texto; padrões reais, escala ampliada)
- **pauli_09_campos (25 s)** — `campos.py campos`. 3 fontes + janelas: (1) placas, Na D2 → dupla (Stark quadrático, ∝ E², para o vermelho; 3/8 : 5/8); (2) eletroímã, Cd 643,8 → tripla (1:2:1); (3) eletroímã, Na D2 → 6 (anômalo). Tempos: linhas 0,3–1,9; placas 3,2, campo 4,2–6,6; ímã 8,4, campo 9,4–11,8; ímã 13,6, campo 14,6–17,0; síntese (pulso) 19,2; parado até 25. Âncoras: fontes x ≈ 458, janelas x = 1260 (±380), linhas y = 230/540/850.
- **pauli_10_inclinacao_B (28 s)** — `campos.py inclinacao_B`. Órbita circular n = k = 2, L = 2ħ, campo B vertical (para cima). Átomo 0,3; B liga 2,2–4,0 (nível sobe: θ = 0 → m = 2); inclinação contínua 4,6–11,8 (nível desliza ∝ cos θ); marcas m = −2..2 e guias 12,4; trava em θ = 60° (m = 1) 13,8; estados m = 2, 0, −1, −2 em 16, 18, 20, 22 (crossfade, cada subnível acende); síntese (5 orientações fantasma, pulso) 24–25; parado até 28. Âncoras: núcleo (620, 560), nível x 1220–1700, subníveis y = 560 − 66·m.
- Render: `.venv/bin/python cenas/06_pauli/campos.py <campos|inclinacao_B|inclinacao_B_rotulos> renders/06_pauli/pauli_<09_campos|10_inclinacao_B|10_inclinacao_B_rotulos>.mp4`.
- Física p09–p10: desdobramentos reais de ~0,01–0,02 nm, ampliados para 100–200 px (só as razões são reais). p09: dupla = Stark quadrático da Na D2 (Δα0 ≈ 197 u.a., α2 ≈ −88 u.a. → deslocamentos 55 : 143, intensidades 3/8 : 5/8); tripla = Zeeman normal do Cd; complexa = Zeeman anômalo da D2. p10: ΔE = μB·B·m com m = 2 cos θ (m > 0 = energia maior, porque o elétron tem carga negativa); só o nível de cima é mostrado (a tripla sai de Δm = 0, ±1, fora da cena).
- **pauli_10_inclinacao_B_rotulos (28 s)** — `campos.py inclinacao_B_rotulos` (pedido do Eudão; rótulos DENTRO do vídeo, `estilo.tipo` cinza): a p10 com os mesmos tempos + L⃗ na ponta do vetor (1,0), B⃗ no alto das linhas de campo da direita (3,2), arco θ entre o eixo do campo e L (5,2), mħ na projeção dourada (12,4), eixo E do diagrama (0,9), "B = 0" na referência tracejada (2,2–12,4) e m = 2 … −2 à direita de cada subnível quando acende (13,8 / 16,3 / 18,3 / 20,3 / 22,3).
- **pauli_08_quantiza_k_rotulos (32 s)** — `elipses.py quantiza_k_rotulos` (pedido do Eudão; rótulos DENTRO do vídeo, `estilo.tipo` cinza, notação moderna ℓ = k − 1, sem fórmula): a p08 com os mesmos tempos + ℓ = 0 e ℓ = 1 na ponta direita das guias (2,7–12,8); n = 1, 2, 3 sob os átomos (y 830; n = 2 em 15,4, n = 1 em 16,0, n = 3 em 16,8); ℓ = 0..n − 1 ao lado da escada de semieixos (21,8), ligados ao ponto dourado por pontilhado, com pulso em 23,4/24,8/26,2.

### Os três números quânticos (n, ℓ, m_ℓ) — `numeros.py` (rótulos no vídeo, `estilo.tipo` cinza; fundo transparente)
- **pauli_11_tres_numeros.mov (52 s, ProRes 4444 com alfa)** — `numeros.py tres_numeros` (a versão sem texto existe como modo `tres_numeros_sem_texto`, não renderizada). Refeita em 2026-12-22 a pedido do Eudão: até 20 s só o n; depois ℓ e m_ℓ. Com alfa a pedido (pontilhados finos sumiriam no branco sobre o fundo do vídeo). Átomo à esquerda (núcleo 560, 540; a = 70·n), árvore de níveis à direita (colunas n x 1110–1270, ℓ 1370–1510, m 1610–1750; cabeçalhos n, ℓ, m_ℓ em y 290; eixo E em x 1040).
  - Ato 1, só n (0–20): órbitas n = 1, 2, 3 (0,5/0,9/1,3) e escada de níveis em escala real de −1/n² (y 960/471/380); pulso no n = 3 em 3,0; Hα: emissão 3→2 em 5,0 e 13,2, reabsorção 2→3 em 8,4 e 17,2 (estouro/implosão + fóton + seta no diagrama); n = 1 e 2 saem em 18,4–19,4.
  - Ato 2, ℓ (20–31): o nível n = 3 se abre em ℓ = 2, 1, 0 (20,0–21,4; y 440/560/920); semieixo menor dourado em 21,0; estados por crossfade: ℓ = 2 (círculo) 21,8, ℓ = 1 23,6, ℓ = 0 25,4, cada um com halo no seu subnível; as três formas juntas 27,2, pulsos 27,8/28,4/29,0; volta ao círculo 29,8.
  - Ato 3, m_ℓ (31–43): a câmera sobe 18° e a órbita deita, o vetor L aparece (31,2–33,2); B liga 33,6–35,4 e cada ℓ se abre em 2ℓ + 1 linhas (24 px por unidade de m); eixo com marcas e projeção dourada, trava em m = 2 em 35,6; trocas m = 1, 0, −1, −2 em 37,2/38,8/40,4/42,0, com halo na linha m.
  - Síntese (43,6–52): as 5 orientações em fantasma; pulsos das colunas n 44,6, ℓ 45,6, m 46,6 (9 linhas = n²); parado até 52. Cortes limpos possíveis em ~19,6 e ~31,0.
- Física p11: níveis de Bohr reais (48 px/eV); subníveis de Sommerfeld abaixo do nível de Bohr com as razões reais ΔE ∝ −(n/k − 3/4), k = ℓ + 1 (0,25 : 0,75 : 2,25), ampliados ~10⁵×; Zeeman normal ΔE = μB·B·m (mesmo espaçamento em todo ℓ, ampliado); inclinação semiclássica cos θ = m/ℓ (|L| = ℓħ, como na p10; moderno m/√(ℓ(ℓ+1))). No H real a estrutura fina separa por j (Dirac), não por ℓ.

### Validação de ℓ e m_ℓ pelos espectros — `validacao.py` (rótulos no vídeo, `estilo.tipo` cinza; fundo branco)
- **pauli_12_estrutura_fina (30 s)** — `validacao.py estrutura_fina`. Diagrama de Grotrian: colunas ℓ = 0, 1, 2 (x 330/590/850, rótulos em y 170), níveis de Bohr tracejados n = 3 (y 250) e n = 2 (y 640), eixo E em x 140. 0,3 referências e rótulos n; 1,4–3,0 os subníveis descem do nível de Bohr; 3,2 janela da Hα (centro 1470, 540; 720×400). Saltos permitidos (seta cresce 0,7 s, flash e componente na janela): 3d→2p 5,0; 3p→2s 8,0; 3s→2p 11,0. Salto proibido 3p→2p (Δℓ = 0, tracejado) 13,6, ✗ 14,6, some 16,4. 18,0–20,0 as componentes se alargam no dubleto observado (Doppler); 21,0 ✓ (canto superior direito da janela) e pulso geral; parado até 30.
- **pauli_13_zeeman (26 s)** — `validacao.py zeeman`. Linha vermelha do Cd (643,8 nm), ℓ = 2 (y 330) → ℓ = 1 (y 760), níveis x 300–960; janela (1470, 545; 640×260). 0,3 níveis + "B = 0"; 2,2 um salto, uma linha (2,9); 6,0–8,0 B liga (linhas de campo à esquerda, B⃗): ℓ = 2 abre em 5, ℓ = 1 em 3 (rótulos m à direita) e a linha vira tripla; grupos de 3 saltos: Δm = +1 em 9,5 (x ≈ 420, linha da esquerda), Δm = 0 em 12,0 (x ≈ 630, central), Δm = −1 em 14,5 (x ≈ 840, direita), rótulos Δm em y 880; 17,5 ✓ e pulso geral; parado até 26.
- Física p12–p13: p12 com ΔE(n, k) = −α²R/n⁴ (n/k − 3/4), k = ℓ + 1 (mesma física da p03: σ − σ_Bohr = +0,073 / +0,402 / −0,071 cm⁻¹, intensidades 1 : 0,65 : 0,15, Doppler a 300 K); subníveis a 300 px/cm⁻¹, separação entre n fora de escala; no H real a estrutura fina vem de j. p13: ¹D₂ → ¹P₁, g = 1 nos dois níveis, então 9 saltos dão só 3 energias (Zeeman normal, 1 : 2 : 1); desdobramento ampliado. O Stark fica com a p09 (fileira das placas).


### As anomalias: Hα menor que o previsto e Zeeman anômalo — `anomalias.py` (rótulos mínimos, `estilo.tipo` cinza; fundo branco)
- Texto gravado (não dá para mudar): "a divisão da linha vermelha do H era menor que o esperado" e "linhas em quarteto ou mais em vez de duas ou três" (Zeeman anômalo, átomos multieletrônicos). O H aparece só na 1ª frase e o quarteto vai para o Na (multieletrônico, sem nome na tela). Semiquantitativo: o foco é a história do princípio de exclusão.
- **pauli_14_halfa_menor (20 s)** — `anomalias.py halfa_menor`. Abre no último quadro da p12. 1,0–2,6 o Grotrian, o eixo, o ✓ e os bastões saem; 2,0–4,4 a janela vai para o centro e cresce (centro 960, 575; 1500×580; x 210–1710, y 285–865); 5,2 guias pontilhadas nos picos previstos (x 629 e 1097) e cota navy tracejada em y 347; 7,5–10,5 o perfil medido se forma: o pico azul escorrega de x 629 para 692, o previsto fica em fantasma e a cota dourada (y 397) encolhe junto; pulso em ~10,8; 12,0 ✗ (1640, 365); parado até 20.
- **pauli_15_zeeman_anomalo (27 s)** — `anomalias.py zeeman_anomalo`. Ícone do átomo em (650, 135): H em 0,3 e átomo de muitos elétrons (2, 8, 1) em 1,6–2,8. Níveis em navy: P (D2) y 330, x 330–610; P (D1) y 450, x 670–950; S y 800, x 330–950; rótulos ℓ = 1 / ℓ = 0 em x ≈ 300. Faixas: previsto (1480, 390) e observado (1480, 700), 680×220; D2 em x 1310 e D1 em x 1650. 3,2 / 3,8 uma seta por linha (B = 0), duas linhas iguais nas duas faixas, ligadas por guia; 5,6–7,6 B liga (linhas de campo à esquerda, B⃗ em (90, 190)), a previsão abre os P em 3 e a faixa de cima vira 3 + 3; setas da previsão D2 8,0 e D1 9,4; 12,0–13,2 crossfade para os subníveis reais (P³⁄₂ 4, P½ 2, S 2) e as setas previstas saem; setas observadas D2 (6) 13,6–15,1 e D1 (4) 16,0–16,9, cada uma acende a sua componente embaixo; 19,0 ✗ na faixa prevista e pulso; parado até 27.
- Física p14–p15: p14 = perfil da p12 + desvio de Lamb (2s½ +0,0353 e 3s½ +0,0105 cm⁻¹), **exagerado ×2,5** (separação dos picos real 0,333 → 0,316 cm⁻¹, −5%; na tela 0,333 → 0,289, −13%). Historicamente o desvio é de 1937–38 (Lamb 1947), e Sommerfeld = Dirac em energia (o "logo" do texto não é histórico). p15 = Na D com fatores de Landé (g = 4/3, 2/3, 2): D1 ±2/3, ±4/3 e D2 ±1/3, ±1, ±5/3 (μB·B); a previsão de 3 + 3 é o Zeeman normal (g = 1). Desdobramento ampliado em relação à separação D1–D2.

### O quarto número quântico (j, Sommerfeld 1920) — `quatro_numeros.py` (cabeçalhos n, ℓ, m_ℓ, j em `estilo.tipo`; fundo branco)
- Família p16–p19 com o mesmo rótulo j (número interno de Sommerfeld; o m_s fica para o Pauli). Qualitativo.
- **pauli_16_quatro_numeros (41 s)** — `quatro_numeros.py quatro_numeros`. Quatro painéis de 480 px (centros x 240/720/1200/1680; órbitas em y 520; cabeçalhos em y 200). 0,3 os três primeiros surgem juntos, sólidos, já na síntese: n com as 3 órbitas concêntricas (n = 3 sólida); ℓ com as 3 formas (mesmo a, núcleo no foco em x 781); m_ℓ com as 5 orientações em fantasma e a órbita atual girando por elas, m = 2 → −2 → 2, uma troca a cada 1,6 s de 0,3 a 13,1 (para em m = 2). Destaque quando cada número é citado: pulso de brilho na órbita e no cabeçalho (~2 s), n 10,0, ℓ 11,3, m_ℓ 12,6. 15,0 entra o painel j (com pulso; nada esmaece) (órbita circular + nível em y 820); 17,5–19,1 o nível se divide em dois (y 794 e 846); j alterna em 20,0/23,5/27,0/30,5/34,0 (halo no subnível atual, a órbita só pulsa); parado até 41. Corte limpo em ~14,8.
- Física p16: qualitativa (a = 55·n; b/a = (ℓ + 1)/3; cos θ = m/ℓ com ℓ = 2). O dubleto do painel j é o dos níveis P das linhas D (p15); separação ilustrativa.
- **pauli_18_rotacao_oculta (10 s, inserto)** — `quatro_numeros.py rotacao_oculta`. O painel j da p16, ampliado e centrado: cabeçalho j em (960, 170), órbita r = 170 em (960, 450) com o elétron girando, dubleto em y 800 e 860 (x 810–1110). 0–0,6 entra; 1,5–2,3 surge a seta curva dourada tracejada (55%, raio 52, em volta do núcleo); 2,0–6,0 dá uma volta (anti-horário); 6,0–7,0 some; 3,0 "?" dourado em (960, 342), com pulso; parado até 10. Deliberadamente vago: sem vetor, sem ligação com os níveis, e o elétron não gira em si (não adiantar o spin). A "rotação oculta" de Sommerfeld/Landé é a do caroço; o desenho não a precisa.
- **pauli_17_j_anomalias (24 s)** — `anomalias.py j_anomalias`. Emenda no último quadro da p15 (mesma geometria; o átomo continua girando). Rótulos j em `estilo.tipo` 44 px: j = 3/2 em (470, 204) às 1,5 s, j = 1/2 do P½ em (810, 380) às 4,4 e j = 1/2 do S em (640, 892) às 6,4; logo depois de cada rótulo, os subníveis do grupo pulsam em dourado, um a cada 0,4 s (4, 2, 2). 9,0–9,8 a previsão 3 + 3 e o ✗ saem; 10,0–11,4 a faixa prevista ganha as 6 linhas da D2 e 11,8–12,6 as 4 da D1 (mesmas posições do observado); 13,5 guias pontilhadas ligam cada linha à observada; 14,8 ✓ em (1765, 330), com pulso nas linhas das duas faixas e nos subníveis; parado até 24.
- Física p17: j moderno (3/2, 1/2; 2j + 1 subníveis). As posições previstas com j usam os fatores de Landé (1921), que reproduzem o observado; o j de Sommerfeld (1920) usava outra convenção. O ✓ é empírico: o j conta os subníveis, mas não tinha base teórica (tema da p18/p19).

### pauli_00_h2_ionizada (10,5 s) — `.venv/bin/python cenas/06_pauli/h2_ionizada.py renders/06_pauli/pauli_00_h2_ionizada.mp4` (sem texto)
Pauli em Munique (1918): o H₂⁺. a₀ = 180 px; centro (960, 540).
| t (s) | Evento |
|---|---|
| 0–1,1 | Dois átomos de H de Bohr (n = 1) se desenham em x = 530 e 1390 |
| 1,0–3,3 | Aproximação até R = 2a₀ (prótons em 780 e 1140; as órbitas se tocam no centro) |
| 3,6–4,8 | Ionização: o elétron da direita sai pela tangente (de ~(1267, 413) para baixo e à direita), com brilho teal, e some; a órbita dele se dissolve |
| 4,5–10,5 | O círculo de Bohr se funde (0,6 s) na órbita clássica de dois centros: oito estável entrelaçando os prótons, que o elétron repassa; o traço acumula |
| ~8,4 | Pulso teal no traço e nos dois prótons ("compartilhado") |
Ressalvas: órbita plana (corte 2D do problema 3D), escala 1 a.u. de tempo = 0,25 s (real 2,4×10⁻¹⁷ s); ionização ilustrativa, sem agente; oito quase periódico (lançado do ponto médio a 54°, v = 1,32 a.u., E = −1,13 hartree), sem deriva e a ≥ 0,60 a₀ dos núcleos; refeita a pedido: a 1ª órbita descia volta a volta e passava a 0,10 a₀ do núcleo (não existe oito que alterne acima/abaixo laço a laço; a alternativa era a planetária, `--orbita planetaria`).

### pauli_20_camadas (25 s) — `.venv/bin/python cenas/06_pauli/camadas.py camadas renders/06_pauli/pauli_20_camadas.mp4` (sem texto)
- Carbono de Bohr, núcleo em (960, 540). 0–0,8 entra o átomo de anéis coplanares (Bohr 1913: 2 elétrons no anel interno R = 95, 4 no externo a = 215), visto de frente. 1,5–4,3 a câmera baixa até ver o átomo de lado: tudo vira uma linha; 5,0–7,0 volta para a vista de frente. 7,2–9,8 o anel externo se abre em 4 elipses de mesmo a (b/a = 1/2, núcleo no foco, afélios em cruz), com pulso de brilho ao fim. 10,5–15,5 os planos saem do plano comum, um de cada vez (escalonados 0,45 s): as 4 elipses apontam para os vértices de um tetraedro (uma para cima) e os 2 círculos internos vão para planos a 120°; ao mesmo tempo, a câmera desce para 22° de elevação e, a partir de 11,0, gira em torno do eixo vertical a 14°/s. 17,0–19,0 surgem duas cascas esféricas translúcidas (interna r ≈ 109, externa r ≈ 415). Até 25 s, o átomo continua girando, com elétrons em movimento.
- Âncoras para texto na edição: margens livres em x < 530 e x > 1390; topo livre acima de y ≈ 120.
- Física: semiquantitativa. Mesmo a → mesmo período no anel e nas elipses externas (Kepler); T_int = T_ext·(R1/a2)^1,5. Escala comprimida: a2/R1 = 2,3 (no modelo de Bohr, ~7, pelo Z efetivo). As elipses 2₁ (b/a = 1/2) penetram o anel interno, como no modelo de Bohr, e passam a ~29 px do centro (núcleo fora de escala, como em toda a série). O texto diz "inclinadas arbitrariamente": a cena mostra orientações distintas e fixas (as do carbono de Bohr de 1922), não um contínuo. Projeção ortográfica feita à mão (sem motor 3D).

### pauli_21_camadas_niveis (25 s) — `.venv/bin/python cenas/06_pauli/camadas.py camadas_niveis renders/06_pauli/pauli_21_camadas_niveis.mp4` (sem texto)
- Emenda no último quadro da p20 (mesma câmera e mesmas fases; o giro continua). 1,0–3,0 o átomo de camadas desliza para (1400, 540) e encolhe para 0,8; 2,5–4,0 surge à esquerda, em (520, 540), o átomo de 1913 como disco plano (anéis coplanares 2 + 4 + disco translúcido), na mesma escala e com a mesma câmera. 4,5–9,5 a câmera baixa de 22° para 3° e volta: o disco vira uma linha, as cascas seguem redondas. 11,0–13,0 o disco sai e o átomo vai para (600, 540). 13,0–14,8 as cascas perdem o preenchimento e a borda vira tracejada (não é parede). 15,0–17,5 órbitas fantasmas de mesma energia (14 de n = 2: elipses k = 1 e círculos k = 2; 7 círculos n = 1, orientações aleatórias) preenchem cada casca, com pulso nas órbitas reais. 18,5–20,5 pontilhados ligam cada casca a um nível à direita (x 1180–1620): n = 2 em y 360 (4 elétrons) e n = 1 em y 830 (2 elétrons). Parado (com giro) até 25.
- Âncoras: disco 1913 (520, 540) e camadas (1400, 540) em 3–11 s; níveis n = 2 (1400, 330) e n = 1 (1400, 800) a partir de 19 s.
- Física: a casca é o envelope das órbitas de mesmo n (mesmo a: afélio ≤ a(1 + e)); são órbitas clássicas de Bohr, não orbitais. Espaçamento dos níveis ilustrativo.

### pauli_19_aceitavel_inventado (30 s) — `.venv/bin/python cenas/06_pauli/quatro_numeros.py aceitavel_inventado renders/06_pauli/pauli_19_aceitavel_inventado.mp4`
- Emenda no último quadro da p16 (t16 = 41 + t). 0–5 parado (a "fantasia"). Painéis n, ℓ, m_ℓ às 5,0 / 7,0 / 9,0: a marca dourada cresce na órbita (raio da n = 3; semieixo menor da elipse ℓ = 0; projeção de L no eixo), uma seta curva tracejada leva até o cabeçalho (+0,5–1,3 s), o cabeçalho e a órbita pulsam (+1,4) e um ✓ teal surge em (x do painel, 880) (+1,5). 11,5 o j pulsa sozinho (nada sai da órbita); 12,3–17,0 a seta da rotação oculta (p18) volta em fantasma (40%), gira e some; 13,0 "?" dourado em (1680, 318). O "?" pulsa às 19,0 e 24,0 (as duas perguntas); parado até 30.
- Âncoras: painéis em x 240/720/1200/1680; ✓ em y 880; espaço livre abaixo dos ✓ (y > 940) para legenda.
- Física: o j veio dos espectros (conta os subníveis, p17); o "do nada" é o dos críticos: sem traço geométrico.

### pauli_22_stoner (26 s) — `.venv/bin/python cenas/06_pauli/stoner.py stoner renders/06_pauli/pauli_22_stoner.mp4` (rótulos em `estilo.tipo`; só os 2/3 à direita, x > 640: o 1/3 esquerdo é da foto do Stoner)
| t (s) | Evento |
|---|---|
| 0–3,2 | Núcleo e cascas n = 1, 2, 3 surgem (câmera elevada 22°, girando 14°/s) |
| 3,2–5,0 | Pontilhados ligam cada casca a um nível à direita |
| 4,8–6,2 | n = 1: 1 célula, o lugar se desdobra em 2 |
| 6,4–8,5 | n = 2: quadrado 2×2 (4 células), desdobra → 8 lugares |
| 8,8–11,3 | n = 3: quadrado 3×3 (9 células), desdobra → 18 lugares |
| 12,6–13,6 | 2 elétrons enchem n = 1 (nível e casca juntos); pulso de casca cheia em 13,6 |
| 14,3–16,4 | 8 elétrons enchem n = 2; pulso em 16,9 |
| 17,4–20,8 | 18 elétrons enchem n = 3; pulso em 21,3 |
| 22–26 | Quadro "parado" (câmera segue girando) |
Rótulos no vídeo: "n = …" à direita de cada nível (x = 1712, de ~4 s), "N = 2, 8, 18" 52 px acima (quando a casca fecha: 13,4 / 16,7 / 21,1 s) e "N = 2n²" em destaque em (1620, 92) a partir de 13 s.
Âncoras (px): núcleo (980, 545); cascas r = 95, 190, 285; níveis x 1380–1680 em y = 865 (n = 1), 615 (n = 2), 335 (n = 3); quadrados centrados em x = 1530.
Rigor: 2n² na contagem moderna (n² células × 2; Stoner somou subgrupos, o par por célula é a leitura de Pauli, 1925); posições dos elétrons na casca ilustrativas; raios ∝ n e níveis qualitativos.

### pauli_23_subniveis (41,1 s) — `.venv/bin/python cenas/06_pauli/stoner.py subniveis renders/06_pauli/pauli_23_subniveis.mp4` (emenda no último quadro da p22, idêntico byte a byte; rótulos em `estilo.tipo`; quadro inteiro)
| t (s) | Evento |
|---|---|
| 0–1,4 | Sai do layout de 2/3: átomo para x = 560 (×1,2), diagrama 280 px à esquerda |
| 1,0–3,0 | Só n = 1 (as outras cascas somem, linhas n = 2, 3 a 25%), pulso; "He" |
| 3,0–4,8 | Volta o n = 2: "Ne" (n = 1 + 2 cheias), pulso |
| 4,8–6,3 | "Ar" = 2-8-8: n = 3 com 3s e 3p cheios e os 10 lugares do 3d vazios, pulso |
| 6,2–7,2 | O 3d se enche; saem N = 2n², n = … e N = … |
| 7,2 / 7,7 / 8,2 | Subdivisão: halo dourado nos "L" de ℓ = 0 (1 célula), ℓ = 1 (3), ℓ = 2 (5) |
| 8,0–10,8 | Cada nível se abre em subníveis; células em fileiras de 2ℓ + 1 |
| 11,0–12,5 | Rótulos 1s, 2s, 2p, 3s, 3p, 3d |
| 18,5–19,5 | n = 1 e 2 esmaecem (40%); casca n = 3 pulsa |
| 20,0 / 21,8 / 23,6 | ℓ = 0, 1, 2 ao lado de 3s, 3p, 3d, com halo dourado na fileira |
| 28,5–32,5 | Diagrama sai; átomo vai ao centro (960, 545) e cresce para ×1,4 |
| 31,5–35,0 | Órbitas fixas (anéis pontilhados) aparecem e se dissolvem |
| 33,5–35,5 | Cascas viram regiões espessas; elétrons passam a vagar dentro delas |
| 35,5–41,1 | Final (movimento contínuo) |
Âncoras (px): átomo em (560, 545), raio externo 342; subníveis x 1140–1578 em y = 930 (1s), 790 (2s), 680 (2p), 535 (3s), 425 (3p), 315 (3d); rótulos nℓ em x = 1600, ℓ = … em x = 1668; "He"/"Ne"/"Ar" em (560, 133); átomo final em (960, 545), raio externo ~440.
Rigor: só He e Ne fecham camadas inteiras; Ar = 2-8-8 (18 no total, n = 3 incompleto; o n = 3 cheio é do Kr, 2-8-18-8). Ordem s < p < d qualitativa (4s/3d fora). Elétrons "vagando" = ilustração de região, não trajetória.

### pauli_24_valencia (41,2 s) — `.venv/bin/python cenas/06_pauli/valencia.py renders/06_pauli/pauli_24_valencia.mp4` (símbolos dos elementos em `estilo.tipo`; quadro inteiro; avulsa, depois da tabela do James)
| t (s) | Evento |
|---|---|
| 0–1,0 | Tabela (linhas 1–3 cheias, 4–7 esmaecidas) e núcleo surgem |
| 1,6 / 2,4 | H, He: 1 elétron por passo, a célula acende junto; n = 1 fecha (pulso 2,7) |
| 2,8–3,4 | Nasce o anel n = 2 |
| 3,6–10,6 | Li → Ne, um elétron por segundo; n = 2 fecha (pulso 10,9) |
| 11,2–15,9 | Nasce o anel n = 3; Na → Ar a cada 0,55 s; fecha em 2-8-8 (pulso 16,2) |
| 17,6 / 20,3 / 23,0 | Crossfade para He, Ne, Ar: camada externa com halo e pulso; célula com halo dourado |
| 24,2–25,2 | O halo dourado desce a coluna 18 (Kr, Xe, Rn, Og) |
| 27,0–28,0 | Ar → Na (2-8-1); células apagam, Na em destaque |
| 28,4–29,4 | Caroço (núcleo + n = 1, 2) esmaece para 38% |
| 29,0–30,0 | Elétron de valência ganha brilho dourado (pulso 30,0) |
| 33,0–34,4 | Na encolhe e sobe; Li e K surgem acima e abaixo (1 elétron de valência cada) |
| 35,0–36,4 | Pontilhados dourados até Li, Na, K; coluna 1 acende de H a Fr |
| 37,4 | Pulso dos três elétrons de valência; quadro final até 41,2 |
Âncoras (px): átomo (380, 540), anéis r = 94, 181, 269; tabela x 700–1882, y 312–768 (célula 60, passo 66; centro da célula = (730 + 66·(col − 1), 342 + 66·(lin − 1))); fase D: Li (380, 200), Na (380, 453), K (380, 793), raio externo 90 / 133 / 177.
Rigor: camadas 2-8-8 (preenchimento real até o K, 2-8-8-1); posições dos elétrons ilustrativas (lugares fixos, giro lento); raios ∝ n. O 18 da narração não aparece como camada cheia (Ar = 2-8-8). He com 2 elétrons externos na coluna 18 (camada cheia).

### pauli_25_restricao (29,3 s) — `.venv/bin/python cenas/06_pauli/restricao.py renders/06_pauli/pauli_25_restricao.mp4` (sem texto; só os 2/3 à direita, x > 640: o 1/3 esquerdo é da foto do Pauli; transição para "O princípio da exclusão"; refeita: 22,3 -> 29,3 s, queda em 20 s)
| t (s) | Evento |
|---|---|
| 0–1,2 | Neônio 3D (cascas n = 1, 2; 2 + 8 elétrons) surge, câmera elevada girando 14°/s |
| 4,5–6,1 | As cascas perdem o preenchimento e a borda fica tracejada |
| 5,8–10,4 | "?" dourado acima do átomo (pulso 6,3) |
| 9,5–11,0 | Pontilhados ligam as cascas aos níveis n = 1, 2 |
| 10,6–11,6 | Estados: 1 célula no n = 1, 2×2 no n = 2, cada uma com 2 lugares vazios |
| 12,0 / 12,5 | 2 elétrons ocupam os lugares do n = 1; casca n = 1 volta sólida com pulso (13,0–13,3) |
| 13,2–16,7 | 8 elétrons ocupam os lugares do n = 2 (a cada 0,5 s, a célula pulsa); casca n = 2 sólida (17,2–17,5) |
| 19,2–19,8 | Os lugares somem (sem restrição) |
| 20,0–21,8 | Os 8 elétrons do n = 2 caem para o n = 1: fileira apertada sobre o nível 1; no átomo, a casca externa encolhe até a interna |
| 22,2–24,5 | ✗ vermelho entre os níveis (pulso 22,5) |
| 24,5–25,9 | Volta o estado real (elétrons sobem, lugares voltam, casca n = 2 reaparece) |
| 26,4 | Pulso em todas as células, cascas e níveis (gancho para a exclusão); quadro até 29,3 |
Âncoras (px): núcleo (1010, 570); cascas r = 145, 290; níveis x 1480–1860 em y = 930 (n = 1) e 610 (n = 2); células centradas em x = 1670; "?" em (1010, 205); ✗ em (1670, 420).
Rigor: sem restrição, o estado de menor energia põe todos os elétrons em n = 1 (o "mesmo nível" do texto). Posições na casca ilustrativas; raios ∝ n; níveis qualitativos. Os 2 lugares por célula repetem a p22 sem dizer de onde vêm (não adiantar o 4º número/spin).

### pauli_26_dois_valores (17 s) — `.venv/bin/python cenas/06_pauli/exclusao.py dois_valores renders/06_pauli/pauli_26_dois_valores.mp4` (rótulos em `estilo.tipo`; só os 2/3 à ESQUERDA, x < 1280: o 1/3 direito é da foto do Pauli)
| t (s) | O que acontece |
|---|---|
| 0,3–2,1 | Fileiras 2s (1 célula) e 2p (3 células), cada uma com o trio (n, ℓ, m_ℓ) e um lugar vazio |
| 2,6–4,7 | As 4 células pulsam na contagem; "n² = 4" (4,1) e ✗ vermelho (5,0) |
| 6,0–7,2 | Nível s ao lado do 2s (pontilhado), "B⃗" (7,2) |
| 7,6–9,4 | O nível se divide em dois; a previsão dos 3 números (um nível só) fica tracejada |
| 9,8–11,4 | Cada célula se divide em dois lugares (halo dourado): 2s, depois 2p |
| 11,6–12,8 | Valores +½ / −½ sob os lugares e ao lado dos subníveis |
| 13,0–13,6 | "2n² = 8" ✓ |
| 13,6–17 | Quadro parado |

### pauli_27_exclusao (20 s, refeita) — `.venv/bin/python cenas/06_pauli/exclusao.py exclusao renders/06_pauli/pauli_27_exclusao.mp4` (emenda no último quadro da p26, idêntico em PNG; diagrama à esquerda + tabela de conjuntos à direita)
| t (s) | O que acontece |
|---|---|
| 0,2–1,0 | Painel do campo e contagem saem; fileira 1s (cheia) aparece |
| 1,0–2,3 | O diagrama encolhe para a esquerda (×0,62; textos ×0,78) |
| 2,2 | Cabeçalho "(n, ℓ, m_ℓ)" no alto da metade direita |
| 2,7–4,7 | Fios dourados: 2 → n, 1 → ℓ, −1 → m_ℓ (trio (2, 1, −1)), números e letras pulsam juntos |
| 4,5–5,8 | O parêntese se abre e entra o m_s (brilho); fio dourado do +½ para o m_s, todos os ±½ pulsam |
| 6,4–11,1 | 10 linhas, uma a cada 0,45 s: o trio da célula e o ±½ do lugar voam para (n, ℓ, m_ℓ, m_s); o elétron entra no diagrama e na linha |
| 11,1 | Camada n = 2 cheia: pulso |
| 11,5–12,6 | 11º elétron chega à célula (2, 1, 1) |
| 12,7–14,0 | Linha nova (2, 1, 1, −½) idêntica à última: colchete dourado (13,1), ✗ (13,5), elétron vermelho treme e é repelido (14,0) |
| 14,3–16,0 | Fileira 3s aparece; os números da linha viram (3, 0, 0, +½); o elétron voa para o 3s; ✓ (16,2) |
| 16,9–18,0 | Síntese: as 11 linhas e os 11 lugares pulsam em sequência |
| 18,0–20 | Quadro parado |

### pauli_28_reconstrucao (14,3 s) — `.venv/bin/python cenas/06_pauli/reconstrucao.py renders/06_pauli/pauli_28_reconstrucao.mp4` (sem texto; layout da p25: 2/3 à direita, x > 640, foto do Pauli à esquerda; o inverso do contrafactual da p25)
| t (s) | O que acontece |
|---|---|
| 0–2,1 | Neônio no contrafactual da p25: 10 elétrons amontoados no n = 1, casca n = 2 sumida; ✗ esmaece (1,5–2,1) |
| 2,2–2,9 | Lugares aparecem (1 célula no n = 1, 2×2 no n = 2); os excedentes abrem espaço dos dois lados da célula do n = 1 |
| 2,8–3,5 | Célula do n = 1 pulsa em dourado (só 2 lugares); os dois primeiros elétrons sentam nela |
| 3,6–9,1 | Os 8 excedentes sobem um a um (0,65 s) para os lugares do n = 2, em arco com brilho dourado; no átomo, cada um volta ao raio da casca n = 2, que reaparece |
| 9,3–10,4 | Casca n = 2 cheia: pulso nas cascas e nos níveis; ✓ teal (9,9) |
| 10,4–14,3 | Quadro parado |

Ressalvas (p26–p28): o 4º número de Pauli (1924) era uma "dupla-valência", não o spin (1925): sem setas ↑↓; m_s e ±½ são notação moderna (pedido do Eudão). O nível que se divide na p26 é um nível s em campo fraco (g = 2, +½ em cima), separação qualitativa. Ordem dos 2p pela regra de Hund. p28 usa neônio (o n = 3 do sódio não cabe nos 2/3). Âncoras sugeridas: "Zeeman anômalo" (1085, 790) na p26 7,6–17 s; "Princípio da exclusão de Pauli" (640, 80) na p27 a partir de ~13 s.

### pauli_29_periodica (13,5 s) — `.venv/bin/python cenas/06_pauli/periodica.py renders/06_pauli/pauli_29_periodica.mp4` (quadro inteiro, símbolos em `estilo.tipo`; só até o U; blocos s, p, d, f = COR_NIVEL[1..4])
| t (s) | O que acontece |
|---|---|
| 0–1,2 | Molde cinza da tabela (18 colunas + faixas f, H…U) entra apagado |
| 1,2 | H acende com pulso |
| 1,2–8,5 | Varredura Z = 1 → 92 acelerando (Ne 3,0; Ar 3,9; Kr 5,3; Xe 6,5; Rn 8,2); cada célula na cor do bloco |
| 8,5 | U acende com halo dourado (fica até 11,8) |
| 8,6 / 9,2 / 9,8 / 10,4 | Blocos s / p / d / f pulsam; cota com ticks mostra a largura 2 / 6 / 10 / 14 colunas |
| 11,0–13,4 | Onda dourada desce pelas colunas (famílias de Mendeleiev), período a período |
| 13,4–13,5 | Quadro final |

Ressalvas: cor = bloco da posição (exceções como Cr, Cu, La, Ce, Th não marcadas); a exclusão dá a capacidade dos subníveis, a ordem de preenchimento é empírica (espectroscopia); Tc, Pm, At, Fr etc. aparecem embora não descobertos em 1925. Âncoras sugeridas: "s" (272, 95), "d" (788, 95), "p" (1476, 95) e "f" (1046, 1025) a partir de 8,6–10,4 s; "H" (229, 195) e "U" (659, 921) já têm símbolo; "Mendeleiev, 1869" (1090, 712) ou foto no canto inferior esquerdo (190–440 × 790–960) em 11–13,5 s.

### pauli_30_sem_exclusao (27 s) — `.venv/bin/python cenas/06_pauli/sem_exclusao.py renders/06_pauli/pauli_30_sem_exclusao.mp4` (quadro inteiro, sem texto; átomos de Bohr planos como na p24, valência = brilho dourado)
| t (s) | O que acontece |
|---|---|
| 0–1,0 | Oxigênio grande (2 + 6) no centro (960, 520) |
| 1,0–2,8 | Elétrons externos ganham brilho dourado (valência), pulso em 2,0 |
| 3,0–7,2 | Os 6 externos caem um a um (a cada 0,72 s) para o n = 1, com flash; o anel n = 2 some, o brilho apaga |
| 7,8–8,8 | O O encolhe (fica em 960, 520) |
| 8,6–9,6 | C (330), N (640) e Na (1290) entram normais, com valência |
| 9,8–11,2 | C, N e Na colapsam juntos para o n = 1 |
| 11,0–11,6 | He de verdade entra em (1640, 520) |
| 12,0–13,5 | Os cinco pulsam em sequência: todos com o mesmo desenho, sem valência |
| 13,6–15,1 | C, N, Na e He saem; o O colapsado sobe e cresce para (960, 470) |
| 15,0–16,0 | Fantasma tracejado da H₂O real (anel n = 2 do O, anéis dos H a 104,5°, pares compartilhados dourados) |
| 15,8–17,6 | Dois H chegam aos lugares do fantasma |
| 17,6–18,3 | Tremem sem se ligar |
| 18,3–19,9 | Os H se afastam; ✗ vermelho em (960, 698) a partir de 19,0 |
| 19,8–21,0 | A cena da molécula encolhe para a esquerda (centro 520) |
| 20,3–21,3 | Dupla hélice entra à direita (x 1020–1790, y 540), girando |
| 22,2–24,4 | As pontes douradas se rompem da esquerda para a direita; as fitas se desfazem em átomos soltos |
| ~25,5–27 | Quadro parado |

Ressalvas: segue o áudio (contrafactual). Sem exclusão, todos iriam ao 1s e os átomos perderiam camadas e valência, mas a ligação química em si não some (o H₂ já põe dois elétrons num orbital); o que some é a saturação da valência e a variedade química, e o efeito mais drástico seria o colapso da matéria (Dyson–Lenard, 1967). O raio do n = 1 fica fixo (na realidade encolheria). O H é igual com ou sem exclusão; a falha vem do O. Hélice qualitativa. Âncoras sugeridas: "sem exclusão" (960, 270) em 2,5–7,5 s; C, N, O, Na, He em (330 / 640 / 960 / 1290 / 1640, 640) em 9–13,5 s; "H₂O" (960, 280) em 15–19,8 s; "DNA" (1405, 380) em 20,5–27 s.

### pauli_31_misterio (10 s) — `.venv/bin/python cenas/06_pauli/quatro_numeros.py misterio renders/06_pauli/pauli_31_misterio.mp4` (layout da p19, avulsa; cabeçalhos n, ℓ, m_ℓ, m_s em `estilo.tipo`)
| t (s) | O que acontece |
|---|---|
| 0–0,8 | Os quatro painéis entram sólidos (o 4º: órbita fixa + nível dividido em dois) |
| 1,0 / 1,8 / 2,6 | Marca dourada na órbita → seta tracejada até o cabeçalho → ✓ teal (n, ℓ, m_ℓ; ✓ em +1,5 s) |
| 3,6 | O m_s pulsa sozinho |
| 3,6–6,8 | Seta dourada fantasma gira em volta do núcleo do 4º painel e some |
| 5,0 | "?" dourado em (1680, 318); pulsa de novo em 7,5 |
| 7,5–10 | Quadro quase parado (elétrons seguem girando) |

Ressalvas: o dubleto do 4º painel = os dois valores do 4º número (como na p26). "Posição dos elétrons" no roteiro → estado. Âncoras: painéis em x 240/720/1200/1680; ✓ em y 880; legenda livre em y > 940.

## 07 — Stern–Gerlach e o spin (vídeo 10; roteiro já gravado; `cenas/07_spin/`)

### spin_01_tres_numeros (28 s) — `.venv/bin/python cenas/07_spin/tres_numeros.py renders/07_spin/spin_01_tres_numeros.mp4` (estilo da p16; cabeçalhos n, ℓ, m_ℓ em `estilo.tipo`)
| t (s) | O que acontece |
|---|---|
| 0,3–4,6 | Círculo de Bohr (n = 3) ampliado no centro, elétron girando |
| 4,6–6,2 | "Sommerfeld": duas cópias do círculo se achatam nas elipses ℓ = 1 e ℓ = 0 (mesmo a, núcleo no foco) |
| 6,4–8,4 | Elipses viram fantasmas; o átomo encolhe para o painel central (ℓ); entram os painéis n e m_ℓ e os cabeçalhos |
| 9,9–12,5 | n: pulso; elétron troca n = 1 → 2 → 3 → 2 (10,5 / 11,5 / 12,5); o nível atual ganha halo |
| 13,4–16,0 | ℓ: pulso; troca ℓ = 2 → 1 → 0 → 1 (14,0 / 15,0 / 16,0) |
| 17,0–20,8 | m_ℓ: pulso; a órbita inclina m = 2 → 1 → 0 → −1 → −2 → 1 (17,6 … 20,8) |
| 21,6–23,9 | Síntese: os três pulsam juntos; ✓ teal sob cada painel (22,4 / 22,9 / 23,4) |
| 24–28 | Quadro parado (elétrons seguem girando) |

Âncoras: painéis em x 400/960/1520; cabeçalhos em y 200; níveis do painel n em y 718–860; ✓ em y 975. Ressalvas: a = 55·n (real ∝ n²); níveis ∝ −1/n² em escala própria; no ℓ, n = 3; no m_ℓ, ℓ = 2, cos θ = m/ℓ.

### spin_02_desconforto (23 s) — `.venv/bin/python cenas/07_spin/desconforto.py renders/07_spin/spin_02_desconforto.mp4` (começa em "embora seu princípio…"; só os 2/3 à ESQUERDA, x < 1280: o 1/3 direito é da foto do Pauli; tabela da p27 ×1,3, rótulos em `estilo.tipo`)
| t (s) | O que acontece |
|---|---|
| 0,2–1,5 | Cabeçalho (n, ℓ, m_ℓ, m_s) e 1ª linha (1, 0, 0, +½) com o elétron, tabela centrada em x ≈ 640 |
| 2,5–4,6 | 2º elétron com o mesmo conjunto: colchete dourado (3,6), ✗ (4,1), elétron vermelho treme |
| 5,2–5,8 | O m_s da linha 2 vira −½; ✓ (5,8) |
| 7,6–10,5 | ✓ sai; "?" dourado sobre a tabela (8,0), pulsa em 10,0 |
| 11,0–12,2 | A tabela desliza para a direita |
| 11,6–14,4 | Neônio plano (2-8) à esquerda, em (300, 560); camadas pulsam (12,6 / 13,3); "?" dourado sobre o átomo (13,9) |
| 15,2–17,5 | A coluna m_s pulsa (cabeçalho + valores); o "?" da tabela vai para cima do m_s (15,6–16,6) |
| 18,6–20,6 | m_s vira fantasma e a linha 2 sobe até coincidir com a 1 (sobreposição) |
| 20,6–21,6 | m_s volta e separa as linhas; m_s e "?" pulsam (21,6) |
| 21,6–23 | Quadro parado |

Âncoras: tabela (fase C+) entre x ≈ 625 e 1240, cabeçalho em y ≈ 380; "?" do átomo em (300, 290), "?" do m_s em ≈ (1100, 255). Ressalva: m_s e ±½ são notação moderna (como na p27).

### spin_03_sg_aparato (17 s) — `.venv/bin/python cenas/07_spin/sg_aparato.py renders/07_spin/spin_03_sg_aparato.mp4` (aparato 3D da figura do OpenStax: forno, colimador, ímã em C com lâmina S e sulco N, placa; paleta azul)
| t (s) | O que acontece |
|---|---|
| 0,2–2,8 | O aparato se monta (forno, colimador, polo N, polo S, placa); câmera em órbita lenta o tempo todo |
| 2,9–7,0 | A fenda do forno acende; a fita (teal) avança e se divide em duas dentro do ímã |
| 7,0–8,8 | As duas marcas ("lábios") aparecem na placa |
| 9,2 | As marcas pulsam em dourado ("caráter quântico") |
| 11,0–12,8 | Lupa no feixe (entre o colimador e o ímã): zoom até os átomos de prata ("imagine os átomos…") |
| 12,6–15,0 | O átomo central vira ímã de barra com linhas de campo; os vizinhos viram pequenos ímãs ao acaso (13,2) |
| 14,7 / 15,4 | Pulso no polo N / no polo S |
| 16,4–17 | Quadro parado (= 1º quadro da spin_04) |

Âncoras (t ≈ 9 s): forno (369, 300), colimador (492, 330), S (1005, 470), N (1005, 870), placa (1496, 697); lupa grande em (1475, 262), r = 196; polos da barra N (1550, 225), S (1400, 225). Ressalvas: deflexão ~10³× (real ≈ 0,2 mm); voo livre até a placa (no original a placa ficava na saída do ímã).

### spin_04–06 (sg_campo 21 s, sg_classico 20,5 s, sg_observado 21,5 s) — `.venv/bin/python cenas/07_spin/sg_experimento.py <sg_campo|sg_classico|sg_observado> renders/07_spin/spin_0N_sg_<…>.mp4` (linha do tempo única, tempo global 24–87; `--frames` em tempo global)
No Premiere o Eudão usa as três a 85 % da velocidade (os tempos abaixo são do MP4; na edição, ÷ 0,85).
| t global (s) | O que acontece |
|---|---|
| 24,0–25,2 | (spin_04) A lupa da parte 1 fecha; fita e marcas somem |
| 25,9–30,6 | A fita sai de novo do forno e entra no ímã; linhas de campo (Laplace 2D) se desenham na face do ímã |
| 31,2–32,8 | A câmera vira de frente para o corte; forno, colimador e placa somem |
| 32,4 / 34,1 | Linhas acendem / tom de \|B\| no vão + seta dourada do gradiente (para cima) |
| 36,8–40,4 | Zoom no vão; átomo-ímã N↑ (37,6); força no N (38,8), no S (39,4), resultante dourada (40,4) |
| 42,3–44,7 | O ímã gira 180°: a resultante encolhe, zera na horizontal e se inverte |
| 45,0–49,6 | (spin_05) Volta à vista oblíqua; ímãs com orientações ao acaso saem do forno (46,0); lupa na placa (49,4) |
| 49,6–59,0 | Faixa contínua na placa; destaques: N↑ (53,4), N↓ (55,3), intermediários μ_z = ½, 0, −½ (56,4/57,0/57,6) |
| 59,6 / 63,4 | Contorno da faixa / faixa vira fantasma tracejado + ✗ (63,8) |
| 65,5–69,6 | (spin_06) ✗ e pontos somem; objetos quânticos (nuvens) saem do forno (66,0) e se abrem em dois lóbulos no ímã |
| 69,6–80,6 | Chegadas: um lóbulo vira ímã alinhado (N↑ em cima, N↓ embaixo), o outro some; seta de B na lupa (75,4); destaques N↑ (76,2), N↓ (78,5); fantasma clássico pulsa (80,2) |
| 81,0–86,6 | A lupa fecha; a fita volta (81,4); halo no trecho único (81,7) e nos dois ramos (83,6) |

Âncoras: corte de frente (32,8–36,8) S (960, 175), N (960, 895), seta do gradiente (520, 540) e, no zoom (38–45), (280, 510); F_N (1000, 300), F_S (1000, 715), resultante (1150, 490); lupa da placa em (1480, 290), r = 225: "previsão clássica"/"observado" em (1480, 545), "B" em (1290, 220). Ressalvas: átomo-ímã do corte com 40 px num vão de ~120 px (real ~10⁻⁷ do vão); só F_z (a componente horizontal se anula na média pela precessão de μ em torno de B); ±15 % de espalhamento pelas velocidades; nuvem = metáfora da função de onda, lóbulos = superposição dos dois caminhos, detecção numa só marca (leitura padrão).
