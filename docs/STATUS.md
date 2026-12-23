# STATUS — animações Verve Científica
_Atualizado: 2026-12-23 (3ª sessão)_

## Entregue
- **01 Einstein:** caixa de átomos, caixa de fótons, lado a lado (`cenas/01_einstein/caixas.py`; MP4s fora deste repo).
- **02 Fotoelétrico:** intensidade, frequência, vermelho × azul, diagrama de energia, função trabalho (`cenas/02_fotoeletrico/`).
- **03 Compton:** experimento, colisão + triângulo de momento, varredura angular + Δλ(θ), onda clássica × partícula (`cenas/03_compton/compton.py`).
- **04 Bohr** (`cenas/04_bohr/bohr.py`, MP4s em `renders/04_bohr/`):
  - 1 colapso clássico; 2 sem radiação (1º postulado); 3 órbitas permitidas; 4 estabilidade;
  - 5 órbitas estacionárias; 5a argumento circular (a órbita como laço); 6 momento angular L = nħ;
  - 7 transições (absorção + emissão) e 8 ΔE = hf (emissão 3→2 + absorção 2→4), as duas no estilo com brilho.
  - Versões com brilho de 1–6, 5a e 7 (`cenas/04_bohr/bohr_brilho.py`, arquivos `*_brilho.mp4`), com os mesmos tempos. A 7 com brilho emenda direto na 5 com brilho. A 6 também tem uma versão com rótulos em Avenir Next (`*_brilho_rotulos.mp4`).
  - Bohr quantitativo (equações no vídeo, `bohr_quant.py`): 9 raios e 10 força aprovadas; 11+12, 13, 14 e 15 renderizadas (ver Em andamento).
  - Espectro do H (`bohr_espectro.py`): 17, 18, 19, 19b, 19c, 20 e 20b renderizadas (ver Em andamento).
  - Equações para a edição em `renders/04_bohr/equacoes/`.
- **05 Bohr–Sommerfeld, Zeeman/Stark e saltos** (`cenas/05_sommerfeld/`, MP4s em `renders/05_sommerfeld/`, rótulos em Avenir #6c6c6c no vídeo): 21 órbitas elípticas → rosetas; 21b H × He (caos); 22 Zeeman normal × anômalo (quantitativo); 23 Zeeman × Stark qualitativo (refeita) + figura 3840×2160; 24 saltos espontâneos (3 átomos idênticos). Aguardando o Eudão assistir.
- **Artes (`cenas/00_artes/`, `renders/00_artes/`):** `velha_teoria_quantica.png` (4K, transparente: Planck, Einstein, Bohr e Sommerfeld, com regras convergindo num "?") e `sommerfeld_alunos.mp4` (16 s: Sommerfeld recruta Pauli 1918 e Heisenberg 1920; layout aprovado, enquadramento dos alunos corrigido). Antes: `arte_rutherford_bohr.png` (Rutherford "pai da física nuclear" × Bohr "pai da física atômica") e `mosaico_thumbs` (MP4 + PNG dos 8 thumbnails da série + `_alfa.mov` transparente com o centro vazio, em `renders/00_artes/`).
- **06 Pauli (vídeo 09; texto em `docs/textos/09_pauli.txt`; `cenas/06_pauli/estrutura_fina.py`, MP4s em `renders/06_pauli/`):** seção "Elétrons em órbitas elípticas", 1º parágrafo: p01 H × átomo complexo (✓/✗), p02 lupa na Hα (linha vira dupla), p03 dubleto (emenda na p02: Bohr 1 pico × observado 2 picos). 2º parágrafo + Sommerfeld (`elipses.py`): p04 círculo → elipse ligados aos subníveis; p05 relatividade (lado a lado, brilho ∝ v², níveis descem 1 : 5); p06 duas setas/duas órbitas/dois picos; p07 elipses fantasmas → banda prevista ✗ → elipse "respira"; p08 elipticidade quantizada (b = a·k/n trava; n = 1, 2, 3 com escada de semieixos). Emendas p03→p04→p06→p07→p08 (p05 avulsa). p08 com rótulos (`quantiza_k_rotulos`: ℓ = 0…n − 1 e n, sem fórmula). Campos externos (`campos.py`): p09 linhas que se dividem (dupla/tripla/complexa), p10 órbita inclinada em B (+ versão `_rotulos` com L⃗, B⃗, θ, mħ, E, m). A antiga p11 (Stark, `inclinacao_E`) foi removida (não serviu). Nova p11 (`numeros.py tres_numeros`, com rótulos, `pauli_11_tres_numeros.mov` com alfa; figura aprovada, timing refeito: até 20 s só o n): os três números n → ℓ → m_ℓ, átomo + árvore de níveis 1 → 3 → 9. p12 (`validacao.py estrutura_fina`): saltos Δℓ = ±1 → dubleto da Hα ✓; p13 (`validacao.py zeeman`): Cd, 9 saltos → tripla ✓. O Stark do trecho fica com a p09. Anomalias (`anomalias.py`, texto gravado: animado como dava): p14 Hα com divisão menor que a prevista (Lamb exagerado ×2,5; emenda na p12) e p15 Zeeman anômalo (H → átomo multieletrônico; Na D previsto 3 + 3 × observado 4 + 6 ✗); aprovadas. p16 (`quatro_numeros.py`, 41 s): painéis n, ℓ, m_ℓ (geométricos) × j (órbita idêntica, só o nível se divide); aprovada. p18 (`quatro_numeros.py rotacao_oculta`, inserto de 10 s): painel j + seta tracejada girando em volta do núcleo + "?" dourado; aprovada. p17 (`anomalias.py j_anomalias`, 24 s, emenda na p15): rótulos j = 3/2, 1/2, 1/2, subníveis contados (4, 2, 2), previsão refeita com j (6 + 4) → ✓; aprovada. p00 (`h2_ionizada.py`, 10,5 s, sem texto): H₂⁺ (Pauli em Munique, 1918): dois H se aproximam até R = 2a₀, um elétron sai, o outro segue um oito estável de dois centros (≥ 0,60 a₀ dos núcleos); aprovada. p19 (`quatro_numeros.py aceitavel_inventado`, 30 s, emenda na p16): marcas douradas órbita → n, ℓ, m_ℓ ✓ × j sem marca, rotação oculta em fantasma + "?". Seção "As camadas eletrônicas" (`camadas.py`, sem texto): p20 `camadas` (25 s): carbono de Bohr, anéis coplanares (1913) → câmera de lado (linha) → 4 elipses → tetraedro 3D (1922) → cascas esféricas; p21 `camadas_niveis` (25 s, emenda na p20): disco plano × camadas (câmera baixa a 3°), casca tracejada + órbitas fantasmas de mesma energia → níveis n = 1 (2 e⁻) e n = 2 (4 e⁻). p20 commitada com OK; p19 e p21 commitadas, aguardando o Eudão assistir. Aguardando o Eudão assistir p01–p13.
- Figura estática (fora do repo): matéria discreta × onda contínua × fótons (PNG/SVG, fundo transparente).

## Em andamento — Bohr e o espectro do H (`cenas/04_bohr/bohr_espectro.py`, equações e rótulos no vídeo)
- Renderizadas hoje, aguardando o Eudão assistir: 17 átomo de H (rótulos núcleo/elétron), 18 fórmula (cadeia ΔE = hf → 1/λ = R(1/n_f² − 1/nᵢ²)), 19 Balmer, 19b (com n = 1 no quadro), 19c (setor de órbitas), 20 séries e 20b (séries com Eₙ, n e nomes; versão pedida).
- A 19 foi superada pela 19b/19c (o n = 1 fora do quadro fazia o n = 2 parecer o fundamental) e a 20 pela 20b. Perguntar se apaga os MP4 antigos.
- Bloco quantitativo (`bohr_quant.py`): 11+12, 13, 14 e 15 ainda sem feedback; 11 e 12 separadas superadas pela fusão.

## Próximos passos
- **Vídeo 09:** feedback de p19, p21 (e p20); depois, o próximo trecho de "AS CAMADAS ELETRÔNICAS" (Stoner 1924: estados por camada, linha 42 de `docs/textos/09_pauli.txt`).
- **Vídeo 09:** feedback de p09, p10_rotulos, p11 (três números) e da p08_rotulos; decidir se a p09 ganha rótulos; com a nova regra (correção sobrescreve o original), decidir se os `_rotulos` da p08/p10 substituem os originais; confirmar ℓ começando em 0 (o Eudão escreveu "l1, l2, l3"). Depois, o próximo trecho do roteiro 09.
- **Vídeo 09 (Pauli):** feedback de p01–p08; depois a p08 segue para a bs_21 (rosetas) e o próximo trecho do roteiro (órbitas inclinadas, "camadas" 3D).
- Eudão assistir à `sommerfeld_alunos` com o novo enquadramento (zoom out em Pauli e Heisenberg).
- Feedback sobre 11–15, 17–20b e 21–24; escolher entre 19b e 19c.
- Próximo trecho do roteiro (fim do bloco de espectroscopia; o que vier depois de Bohr).

## Decisões em aberto
- Roteiro 09 (camadas, sugestão enviada): "inclinadas arbitrariamente" contradiz a quantização espacial; a p20 mostra orientações distintas e fixas (carbono de Bohr, 1922). Elipses 2₁ com b/a = 1/2 passam a ~29 px do centro (penetrantes, real no modelo); se incomodar, b/a ≈ 0,6.
- Roteiro 09 (gravado, não muda): o "logo" da Hα menor é anacrônico (Houston 1937, Williams 1938, Lamb 1947; Sommerfeld = Dirac em energia); o Zeeman anômalo é de 1897–98 (anterior a Bohr); a "rotação oculta" é do caroço (Sommerfeld/Landé), não do elétron. As cenas contornam sem contradizer o áudio.
- p14→p15→p16: a p14 abre no último quadro da p12, mas no vídeo vem depois da p13 (crossfade na edição; o Eudão decidiu deixar assim).
- Roteiro 09 (validação, sugestões enviadas): o modelo não *explicava* os saltos (postulados), previa quais eram permitidos (Δℓ = ±1, Δm = 0, ±1); o Stark do H é de Epstein/Schwarzschild (quantização parabólica, não ℓ); m_ℓ valida só o Zeeman normal (validação forte: Stern–Gerlach 1922).
- Roteiro 09 (três números, sugestões enviadas): "inquestionáveis" exagera (o Zeeman anômalo exigia um 4º número, o j de Sommerfeld, 1920: gancho para o Pauli); m_ℓ só separa níveis com campo aplicado.
- Roteiro 09 (campos): "dependendo do ângulo, a energia mudaria" precisa de "só alguns ângulos são permitidos" (ângulo contínuo alargaria a linha, não a dividiria); no Stark, o que conta é a orientação da elipse. Sugestão enviada.
- O ℓ é desenhado por fonte reserva (a Avenir não tem o glifo); fixar no `FONTE_GLIFO` se destoar.
- Roteiro 09 (enviado): a relatividade não justifica as elipses (elas são keplerianas); ela quebra a degenerescência círculo × elipse de mesmo n. Sommerfeld quantizou L = kħ (daí b/a = k/n); o k de Sommerfeld = l + 1.
- p05 é avulsa (corte seco); se o Eudão quiser, pode virar emenda. Commit da p04–p08 aguardando aprovação visual.
- Roteiro 09 (sugestões enviadas): "Bohr explicava bem apenas Balmer" → as séries do H (e o He⁺); m_s de Sommerfeld em 1920 é anacronismo (era o número quântico interno j; o de dois valores é de Pauli, 1924); a quantização das elipses e a estrutura fina são de Sommerfeld (1916); H₂⁺ = dois prótons e um elétron (não "dois átomos"); "ah hoc"; Stoner contou por subnível, 2(2l+1).
- p03: setas de emissão (para baixo), não de excitação como na figura de referência (espectro de Michelson era de emissão). Confirmar.
- Sommerfeld aparece com 49 anos (em 1918, ano do recrutamento); a alternativa é 42 (≈1911, início do trabalho quântico dele). Versão com alfa da `sommerfeld_alunos`?
- Roteiro: "quantização da radiação de Planck" → da energia (dos osciladores); falta "?" em "de onde vinham as regras quânticas"; "livres das limitações dos modelos anteriores" exagera (Heisenberg e Pauli começaram dentro da velha teoria); "cientistas pesquisadores" é redundante.
- Título da arte: "Velha teoria quântica" (termo histórico) × "velha mecânica quântica".
- Roteiro (Sommerfeld/Zeeman): sugerido dizer que o modelo acertava o Zeeman normal e o Stark do H (Epstein, 1916) e falhava no Zeeman anômalo (spin, 1925). A 23 usa padrões ilustrativos; na linha B do Stark, a "previsão" é genérica.
- 24: a absorção não é espontânea (precisa de fóton); serve só para rearmar os átomos. Confirmar se convém.
- Texto do roteiro (espectro): "quase vinte anos" → quase trinta (1885 → 1913); 486 nm é azul-esverdeada (não verde), 434 nm azul-violeta, e há a 4ª linha visível (410 nm, violeta, 6→2); "concordância exata" → ~0,05%; Lyman observada em 1906 (identificada em 1914), então "prevista" é parcial. Notação n_f/nᵢ no lugar de n_low/n_high.
- Níveis da 20b em escala log de |E| (a figura de referência usa espaçamento igual, sem base física): confirmar.
- `caixa_fotons.mp4` não está neste repo: regenerar em `renders/01_einstein/` se for usada no trecho do 3º postulado.
- Texto do roteiro: Bohr (1913) partiu de Planck, não dos quanta de luz de Einstein (sugerida outra redação); "mudar em múltiplos de h/2π" → "assumir valores múltiplos".
- Texto do roteiro quantitativo (sugestões enviadas): me⁴/(8ε₀²h²) = 13,6 eV é a *energia* de Rydberg, não a constante R∞ (1,097×10⁷ m⁻¹); "o valor do momento é mrv" → "momento angular"; usar módulos na equação da força.
- Rótulos dentro do vídeo: agora há o `estilo.tipo` (cinza #6c6c6c). Migrar a 6 com rótulos (que usa `rotulo`, navy) para ele?
- O PATH do shell do Claude Code não tem `/opt/homebrew/bin` (o ffmpeg some). Contornado com `export PATH=/opt/homebrew/bin:$PATH`; a solução de vez (`~/.bash_profile` ou `env` no `.claude/settings.json`) depende do OK do Eudão.
- Compton com λ real (Mo Kα); variantes com fundo transparente.
