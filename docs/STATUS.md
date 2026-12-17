# STATUS — animações Verve Científica
_Atualizado: 2026-12-16_

## Entregue
- **01 Einstein:** caixa de átomos, caixa de fótons, lado a lado (`cenas/01_einstein/caixas.py`; MP4s fora deste repo).
- **02 Fotoelétrico:** intensidade, frequência, vermelho × azul, diagrama de energia, função trabalho (`cenas/02_fotoeletrico/`).
- **03 Compton:** experimento, colisão + triângulo de momento, varredura angular + Δλ(θ), onda clássica × partícula (`cenas/03_compton/compton.py`).
- **04 Bohr** (`cenas/04_bohr/bohr.py`, MP4s em `renders/04_bohr/`):
  - 1 colapso clássico; 2 sem radiação (1º postulado); 3 órbitas permitidas; 4 estabilidade;
  - 5 órbitas estacionárias; 5a argumento circular (a órbita como laço); 6 momento angular L = nħ;
  - 7 transições (absorção + emissão) e 8 ΔE = hf (emissão 3→2 + absorção 2→4), as duas no estilo com brilho.
  - Versões com brilho de 1–6, 5a e 7 (`cenas/04_bohr/bohr_brilho.py`, arquivos `*_brilho.mp4`), com os mesmos tempos. A 7 com brilho emenda direto na 5 com brilho. A 6 também tem uma versão com rótulos em Avenir Next (`*_brilho_rotulos.mp4`).
  - Equações para a edição em `renders/04_bohr/equacoes/`.
- Figura estática (fora do repo): matéria discreta × onda contínua × fótons (PNG/SVG, fundo transparente).

## Em andamento — Bohr quantitativo (plano aprovado em 2026-12-17; nada implementado ainda)
Trecho do roteiro: dedução de rₙ e Eₙ. **Equações DENTRO do vídeo** (exceção aprovada à regra 2, vale para este bloco):
- **Fonte e tamanho:** Avenir Next, símbolos em itálico e números em pé; a fonte tem ε, π, ħ e ν, mas não "₀" (subscrito desenhado à mão). Corpo de ~64 px na equação principal e ~48 px nas secundárias.
- **Ferramenta:** mini-tipógrafo novo em cairo no `estilo` (frações, expoentes, subscritos, cor e opacidade por termo, termos que se movem). Partir de `rotulo()` em `cenas/04_bohr/bohr_brilho.py`.
- **Layout e cor:** átomo à esquerda, equações à direita (x ≈ 1050–1850). Cada termo na cor do elemento: força em dourado, r e n em `COR_NIVEL`. Na substituição, o termo voa de uma equação para a outra.
- **Estilo:** sempre com brilho.

| # | Informação | Animação |
|---|---|---|
| 9 | Intro "raios e energias" | Órbitas n = 1, 2, 3 (r = 50 / 200 / 450 px, centro (960, 540)). Raios crescem do núcleo em leque, com ponta luminosa, na cor de n. Rótulos r₁, r₂, r₃ opcionais. 3 raios, não 4 (com r ∝ n², n = 1 ficaria colado no núcleo). |
| 10 | Força elétrica = centrípeta | Vetores v (tangente), F (dourado) e r. F = ma → (1/4πε₀)·e²/r² = m·v²/r, termo a termo (módulos, sem os sinais confusos do roteiro). |
| 11 | L = mvr = nħ | Perspectiva da cena 6 com r, v e L. L trava em nħ; a equação vai de L = mvr a v = nħ/(mr). |
| 12 | r = a₀n² | v entra na equação da força (o roteiro pula esse passo) → r = (ε₀h²/πme²)·n² = a₀n², com a₀ ≈ 52,9 pm. Órbitas com a₀, 4a₀, 9a₀. |
| 13 | n ≠ 0, estabilidade postulada | Reaproveitar `bohr_4_estabilidade_brilho` + n = 1 em destaque e r₁ = a₀. |
| 14 | E = K + U | Barras K (+), U (−, o dobro de K) e E = U/2 = −K. E = ½mv² − (1/4πε₀)·e²/r → (usando mv² da 10) E = −(1/8πε₀)·e²/r. |
| 15 | Eₙ = −13,6 eV/n² | Átomo n = 1..4 + diagrama de níveis a ~60 px/eV (escala declarada: com 255 px/eV o n = 1 não cabe). Órbita e nível de mesmo n acendem juntos. Eₙ = −(me⁴/8ε₀²h²)·(1/n²) = −13,6 eV/n². |
| 16 | Trunfo: o espectro | Reaproveitar 7 e 8 com brilho; o Balmer fica para o trecho seguinte. |

Ordem: tipógrafo + piloto (9 e 10) para o Eudão aprovar o visual das equações; depois 11–15. Atualizar a regra 2 no CLAUDE.md e no guia quando o piloto for aprovado.

## Próximos passos
- Implementar o plano acima (sessão nova). Depois, o trecho das linhas espectrais e da série de Balmer.

## Decisões em aberto
- `caixa_fotons.mp4` não está neste repo: regenerar em `renders/01_einstein/` se for usada no trecho do 3º postulado.
- Texto do roteiro: Bohr (1913) partiu de Planck, não dos quanta de luz de Einstein (sugerida outra redação); "mudar em múltiplos de h/2π" → "assumir valores múltiplos".
- Texto do roteiro quantitativo (sugestões enviadas): me⁴/(8ε₀²h²) = 13,6 eV é a *energia* de Rydberg, não a constante R∞ (1,097×10⁷ m⁻¹); "o valor do momento é mrv" → "momento angular"; usar módulos na equação da força.
- Rótulos dentro do vídeo: foi uma exceção só para o gráfico da 6. Vira padrão para gráficos? Se sim, `rotulo` vai para o `estilo`.
- Neste terminal o PATH não tinha `/opt/homebrew/bin` (o ffmpeg sumia). Conferir o ambiente do shell do Claude Code.
- Compton com λ real (Mo Kα); variantes com fundo transparente.
