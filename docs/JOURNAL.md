# JOURNAL — animações Verve Científica
Entradas mais recentes no topo.

## 2026-12-25 (2ª sessão) — Spin (vídeo 10): três números, desconforto e Stern–Gerlach
- Feito: `cenas/07_spin/tres_numeros.py` -> `spin_01_tres_numeros.mp4` (28 s); `desconforto.py` -> `spin_02_desconforto.mp4` (23 s, 2/3 à esquerda); `sg_aparato.py` -> `spin_03_sg_aparato.mp4` (17 s); `sg_experimento.py` -> `spin_04_sg_campo` (21 s), `spin_05_sg_classico` (20,5 s), `spin_06_sg_observado` (21,5 s). Nova regra no CLAUDE.md: roteiro já gravado, sem sugerir correções no texto (só erro grave, como comentário no slide).
- Decisões (e por quê): 1ª versão do SG (bloco de 87 s de uma vez, prismas com contorno navy) rejeitada como "amadora"; refeita por partes, com o aparato da figura do OpenStax (forno, colimador, ímã em C com lâmina S e sulco N, placa), faces sombreadas sem contorno grosso e linhas de campo na face do ímã. Paleta só em azuis (feixe teal, forno em aço azulado); dourado só nos pulsos. Ideia do Eudão (animação francesa da Wikipédia): clássico = pequenos ímãs, quântico = "objetos quânticos"; feito como nuvem azul sem eixo que se abre em dois lóbulos no ímã (superposição) e é detectada numa só marca, virando ímã N↑ ou N↓ na lupa. Partes 2–4 numa linha do tempo única (tempo global 24–87) com o mesmo aparato.
- Problemas e soluções: tempos estimados por sílabas (7,4 sílabas/s) ficaram 15 % rápidos: o Eudão tocou spin_04–06 a 85 % no Premiere; a spin_03 foi refeita para 17 s com a lupa em 11 s (tempos dados por ele). Pintor com feixe por trechos dava fita serrilhada (polígono contínuo por trecho e ordem fixa); emendas de peças do ímã (uma peça por polo); campo da culatra com queda linear (bobina) para não concentrar linhas no canto.
- Preferências do Eudão: não gravar no guia o que ele não aprovou; animar por blocos menores; identidade visual em azuis (não gostou do laranja); figuras de referência de livro para montar aparatos.
- Próximo: feedback da spin_03 (17 s) e da oferta de câmera lenta nativa da spin_04–06; próximo trecho do roteiro 10.

## 2026-12-25 — Thumbnail do vídeo 09 (quarto número quântico)
- Feito: `cenas/00_artes/thumb_quarto_numero.py` -> `renders/00_artes/thumb_quarto_numero.png` (3200×1120, transparente), testado composto sobre a thumb do Eudão (Pauli de perfil, fundo amarelo, título "Pauli e o enigmático quarto número quântico").
- Decisões (e por quê): fileira n, ℓ, m_ℓ, "?" (traduz o título e liga às p19/p31) em vez de elipses (já usadas no vídeo anterior) ou setas ↑↓ (entregam o enigma e são anacrônicas em 1924); 4ª casa no laranja do logo (#dc7545), porque o dourado some no amarelo.
- Problemas e soluções: símbolos finos no tamanho de thumb (tam 170 → 205, borda 3 → 5); brilho laranja invisível no amarelo (removido).
- Ideias de thumb discutidas para depois: foto Bohr + Pauli com o pião (Lund, 1951) para o vídeo do spin; "por que você não atravessa o chão"; "a regra que segura estrelas".
- Próximo: feedback de p29–p31 e o próximo trecho do roteiro 09 (spin).

## 2026-12-23 (7ª sessão) — Pauli (vídeo 09): tabela periódica (p29), sem exclusão (p30) e o mistério do 4º número (p31)
- Feito: `cenas/06_pauli/periodica.py` -> `pauli_29_periodica.mp4` (13,5 s); `sem_exclusao.py` -> `pauli_30_sem_exclusao.mp4` (27 s); modo `misterio` em `quatro_numeros.py` -> `pauli_31_misterio.mp4` (10 s). Nenhuma refação.
- Decisões (e por quê): p29 com uma só cena para três informações (13,5 s não comportam mais): molde cinza (empírico) → varredura por Z nas cores de bloco (COR_NIVEL[1..4] = s, p, d, f) → cotas de largura 2/6/10/14 (o 2(2ℓ + 1) da p23) → onda dourada pelas colunas (famílias de Mendeleiev); só até o U, com símbolos (escolhas do Eudão). p30 com átomos de Bohr planos (vocabulário da p24): queda de todos para o n = 1, fileira C, N, O, Na + He (todos iguais), H₂O (o H não muda; a falha vem do O), dupla hélice com pontes douradas (= ligações) que se desfaz. p31 reaproveita a p19 num modo novo (a p19 é de 30 s e emendada), 4º cabeçalho direto como m_s (consistência com p26/p27).
- Problemas e soluções: cotas da p29 encostavam nas junções dos blocos (folga de 6 px, ticks na cor do bloco); s e p pouco distintos (mais opacidade no preenchimento); átomos da fileira da p30 pequenos demais para o quadro inteiro (escala 0,62 → 0,8).
- Preferências do Eudão: duração exata dada por ele para cada trecho; quadro inteiro quando não houver foto.
- Próximo: feedback de p29–p31; próximo trecho do roteiro 09.

## 2026-12-23 (6ª sessão) — Pauli (vídeo 09): o quarto número (p26), a exclusão (p27) e a reconstrução (p28)
- Feito: `cenas/06_pauli/exclusao.py` -> `pauli_26_dois_valores.mp4` (17 s) e `pauli_27_exclusao.mp4` (20 s, refeita 1×); `reconstrucao.py` -> `pauli_28_reconstrucao.mp4` (14,3 s).
- Decisões (e por quê): p26/p27 numa linha do tempo única (fatias emendam com quadro idêntico em PNG). 4º número como "dois lugares por célula" (continuidade com a p22) + nível s que se divide em B (a duplicação do Zeeman anômalo), sem setas de spin (anacrônico em 1924). Na refação da p27, a pedido do Eudão: diagrama encolhe, cabeçalho (n, ℓ, m_ℓ) com fios dourados ligando o trio às letras, entra o m_s, cada elétron vira uma linha da tabela; exclusão = duas linhas idênticas (colchete + ✗), a linha se transforma em (3, 0, 0, +½) ✓. p28 com neônio (o n = 3 não cabe nos 2/3) como inverso da p25.
- Problemas e soluções: frações empilhadas se sobrepunham na tabela (½ numa linha só); o tipógrafo espaça o "+" como operador (Esp(−0,24) no `meio_inline`); vírgulas alinhadas por posição fixa por coluna.
- Preferências do Eudão: a p27 é "a animação mais importante do roteiro": precisa, elegante e acima de tudo intuitiva; quer explicitar que os parênteses são (n, ℓ, m_ℓ) e o 4º vira (n, ℓ, m_ℓ, m_s). Foto do personagem pode ficar à direita (cena nos 2/3 da esquerda).
- Próximo: feedback de p27/p28; próximo trecho do roteiro 09.

## 2026-12-23 (5ª sessão) — Pauli (vídeo 09): valência (p24) e restrição por estado (p25)
- Feito: `cenas/06_pauli/valencia.py` -> `pauli_24_valencia.mp4` (41,2 s) e `restricao.py` -> `pauli_25_restricao.mp4` (29,3 s, refeita 1×).
- Decisões (e por quê): p24 com átomo de Bohr plano (desenho clássico da química) + tabela de 18 colunas desenhada (sem imagem externa), símbolos em `estilo.tipo`, quadro inteiro; Ar 2-8-8 e K 2-8-8-1 para não fingir camada de 18. p25 reaproveita o layout da p22 (átomo 3D + níveis com lugares): cascas tracejadas + "?" → lugares ocupados → contrafactual (todos caem para n = 1) ✗ → estado real volta como gancho para a exclusão.
- Problemas e soluções: a p25 foi pedida com 22,3 s; o Eudão corrigiu para 29,3 s com a queda em 20 s (retime). Ele viu 22 s de novo: era cache do player (ffprobe: 879 quadros); fechar e reabrir resolveu.
- Preferências do Eudão: imagem do personagem no 1/3 esquerdo quando pedir 2/3; "ocupe o espaço todo" quando não houver foto.
- Próximo: feedback de p24/p25; seção "O princípio da exclusão".

## 2026-12-23 (4ª sessão) — Pauli (vídeo 09): Stoner 2n² (p22) e subníveis (p23)
- Feito: `cenas/06_pauli/stoner.py`, modos `stoner` -> `pauli_22_stoner.mp4` (26 s, refeita 1× com rótulos) e `subniveis` -> `pauli_23_subniveis.mp4` (41,1 s, refeita 1×). Commit 02cc0cd (docs da 3ª sessão) + push.
- Decisões (e por quê): 2n² visto como quadrado n×n de células (n²) com 2 lugares cada; o mesmo quadrado se decompõe em "L"s de 1, 3, 5 células = ℓ = 0, 1, 2 (2ℓ + 1 m_ℓ), o que liga Stoner aos subníveis sem quebra (bate com a tabela de estados do H que o Eudão enviou). Rótulos: N = 2n² em destaque + "n = …"/"N = …" nos níveis (a fórmula repetida nos 3 níveis poluía). Gases nobres: He, Ne e Ar honesto (2-8-8, 3d vazio), escolha do Eudão.
- Problemas e soluções: p23 começou nos 2/3 e o Eudão pediu o quadro inteiro: transição de 1,4 s a partir do layout da p22 (a emenda continua idêntica byte a byte). Subdivisão movida para 7,2 s pela narração.
- Preferências do Eudão: p22 com o 1/3 esquerdo livre (foto do Stoner); a p23 usa o quadro inteiro; timing fino definido por ele a partir da narração.
- Próximo: feedback de p22/p23; trecho seguinte (tabela, valência, exclusão).

## 2026-12-23 (3ª sessão) — Pauli (vídeo 09): p19 aceitável × inventado; camadas 3D (p20, p21)
- Feito: modo `aceitavel_inventado` em `quatro_numeros.py` -> `pauli_19_aceitavel_inventado.mp4` (30 s); `cenas/06_pauli/camadas.py` -> `pauli_20_camadas.mp4` (25 s) e `pauli_21_camadas_niveis.mp4` (25 s). Commits debbe86 (docs da sessão anterior), c3281f7, ff91861.
- Decisões (e por quê): 3D sem motor (projeção à mão + câmera girando) é viável no estilo. Carbono de Bohr (2 + 4, tetraédrico, 1922) em cena única: mais legível que o neônio. Para "disco × camadas", girar o azimute não muda um disco; a câmera baixa a 3° (o disco vira linha, as cascas seguem redondas). "Camadas não são físicas": órbitas periódicas não formam nuvem em 10 s, então a casca virou o envelope de órbitas fantasmas de mesmo a, com borda tracejada e ligação aos níveis.
- Problemas e soluções: na 1ª prévia da p20, o U do referencial apontava o periélio (as elipses ficavam opostas ao tetraedro); corrigido o sinal. A refatoração para a p21 foi conferida: quadro da p20 idêntico byte a byte.
- Preferências do Eudão: cenas com 3D intuitivo, qualitativo/semiquantitativo; ~25 s por trecho.
- Próximo: feedback de p19/p21; trecho do Stoner (estados por camada).

## 2026-12-23 (2ª sessão) — Pauli (vídeo 09): H₂⁺ (p00) e o j conta os subníveis (p17)
- Feito: `cenas/06_pauli/h2_ionizada.py` -> `pauli_00_h2_ionizada.mp4` (10,5 s, refeita 1×); modo `j_anomalias` em `anomalias.py` -> `pauli_17_j_anomalias.mp4` (24 s). Commits 8a3cec7, 7bc112d.
- Decisões (e por quê): no H₂⁺, o texto diz "dois átomos compartilhando um elétron", então a cena mostra dois H que se aproximam até R = 2a₀ e um elétron que sai (dois prótons + um elétron, sem contradizer o áudio). Órbita clássica real de dois centros (RK4 adaptativo). Na p17, j moderno (3/2, 1/2), posições das linhas pelos fatores de Landé (1921), ✓ empírico.
- Problemas e soluções: a 1ª órbita (oito a partir do círculo, v = 0,9) descia volta a volta e passava a 0,10 a₀ do núcleo. O Eudão pediu laços alternando acima/abaixo; a busca mostrou que no oito a deriva é sempre monotônica (precessão lenta), então havia duas saídas: oito quase periódico (estável) ou órbita planetária (roseta). Ele escolheu o oito estável (≥ 0,60 a₀). Os rótulos j encostavam nos níveis e foram afastados.
- Preferências do Eudão: cenas com "glamour", elegantes e limpas; trajetórias clássicas não podem derivar nem passar irrealisticamente perto do núcleo.
- Próximo: p19 `aceitavel_inventado`.

## 2026-12-23 — Pauli (vídeo 09): inserto da rotação oculta (p18)
- Feito: modo `rotacao_oculta` em `cenas/06_pauli/quatro_numeros.py` -> `pauli_18_rotacao_oculta.mp4` (10 s). Commit cbde34e.
- Decisões (e por quê): em vez da p18 planejada (caroço com vetores paralelo × antiparalelo, que é o modelo de Landé e explicaria demais), um inserto deliberadamente vago: o painel j da p16 + seta curva dourada tracejada que dá uma volta em torno do núcleo e some + "?". Sem vetor, sem ligação com os níveis, sem elétron girando em si (não adiantar o spin). O próprio texto trata a ideia como duvidosa.
- Problemas e soluções: o "?" encostava no arco; arco reduzido (raio 52) e "?" subido.
- Preferências do Eudão: para ideias que o roteiro chama de "inexplicáveis", ele avalia se a cabeça falando basta; aceitou um inserto curto (8–10 s).
- Próximo: p17 `j_anomalias` (emenda na p15) e p19 `aceitavel_inventado`.

## 2026-12-22 (5ª sessão) — Pauli (vídeo 09): anomalias (p14, p15) e o quarto número j (p16)
- Feito: `cenas/06_pauli/anomalias.py` (p14 `halfa_menor`, p15 `zeeman_anomalo`) e `quatro_numeros.py` (p16, refeita 2× só no timing/destaque). Commits 7d04bca, 9b65d47, 49c72c1.
- Decisões (e por quê): o texto gravado mistura H e Zeeman anômalo; o H ficou só na 1ª frase (p14: desvio de Lamb, exagerado ×2,5, separação real −5%) e o quarteto foi para o Na (p15, fatores de Landé reais, previsão 3 + 3 pelo Zeeman normal). Rótulo do 4º número: j (número interno de Sommerfeld; m_s só com o Pauli). Família p16–p19 planejada e aprovada.
- Problemas e soluções: a p14 parte da p12 (dubleto da Hα), não da p13 (a linha vermelha da p13 é do Cd); o Eudão aceitou. O Eudão achou que a p16 não tinha 41 s: o ffprobe mede 41,0 s (provável cache do player). Commit feito uma vez sem o OK dele (9b65d47): não repetir.
- Preferências do Eudão: análises **semiquantitativas**, a serviço da história do princípio de exclusão; quando o áudio já está gravado, animar o possível sem contradizer a narração. **Destaque de painel = pulso de brilho, com tudo sólido** (esmaecer os painéis a maior parte do tempo não faz sentido). No m_ℓ, a órbita tem que girar pelas orientações (não ficar parada com L fixo). Uma cena de cada vez.
- Próximo: p17 `j_anomalias`, depois p18 e p19.

## 2026-12-22 (4ª sessão) — Pauli (vídeo 09): três números quânticos e validação de ℓ e m_ℓ (p11–p13)
- Feito: a p11 antiga (`inclinacao_E`) foi removida (script e MP4) e o número 11 reaproveitado. `cenas/06_pauli/numeros.py` (`tres_numeros`, p11 em `.mov` com alfa) e `validacao.py` (`estrutura_fina` p12 e `zeeman` p13). Em `estilo.render()`, a extensão `.mov` gera ProRes 4444 com alfa (des-premultiplicado, qscale 11, alfa de 8 bits).
- Decisões (e por quê): uma só cena cumulativa n → ℓ → m_ℓ com árvore de níveis (escada 1/n² real). p12: diagrama de Grotrian com saltos Δℓ = ±1 que acendem as componentes de Hα, salto 3p→2p proibido (✗) e alargamento Doppler até o dubleto da p03. p13: Zeeman normal da linha do Cd 643,8 nm (9 saltos, 3 energias). O Stark do trecho fica coberto pela p09.
- Problemas e soluções: na 1ª p11 o fóton do 2º ciclo de Hα cruzava o diagrama, então os tempos foram escolhidos para mantê-lo à esquerda. Os rótulos de m_ℓ se sobrepunham (escada subida, grupos mais espaçados). O .mov saiu com 641 MB e caiu para 322 MB com qscale 11. Na p13, as linhas de B cobriam o "ℓ = 2" e foram movidas para a borda.
- Preferências do Eudão (no CLAUDE.md e no guia): **correção sobrescreve o original, com o mesmo nome** (nada de `_rotulos`/`_v2`). **Fundo branco por padrão; transparência só quando ele pedir** (vale quando há traço fino que sumiria no branco sobre o fundo do vídeo no Premiere). Na p11: até 20 s, só n; depois ℓ e m_ℓ.
- Próximo: feedback de p11–p13; decidir se a p08 e a p10 `_rotulos` substituem os originais; o próximo trecho do roteiro 09.

## 2026-12-22 (3ª sessão) — Pauli (vídeo 09): Stark e Zeeman (p09–p11) e rótulos na p08 e na p10
- Feito: `cenas/06_pauli/campos.py` com `campos` (p09), `inclinacao_B` (p10), `inclinacao_B_rotulos` e `inclinacao_E` (p11); `elipses.py quantiza_k_rotulos` (p08 com ℓ e n). MP4 em `renders/06_pauli/`.
- Decisões (e por quê): na p09, padrões reais em vez de uma "dupla" de Stark inventada (Stark quadrático da Na D2 = dupla; Cd = tripla; D2 no ímã = 6). Na p10, só o nível de cima, com m = 2 cos θ quantizado (θ = 0, 60, 90, 120 e 180°). Na p11, o Stark como orientação da elipse (posição média do elétron) e o círculo sem deslocamento. Rótulos como modos novos (`*_rotulos`).
- Problemas e soluções: o rótulo L colidia com a ponta do vetor quando L aponta para baixo, então foi deslocado para a direita da ponta. A Avenir não tem ℓ (fonte reserva, ok no quadro).
- Preferências do Eudão: rótulos só onde fazem falta (vetores, eixos, números quânticos), **sem a fórmula** b/a = (ℓ + 1)/n (achou exagerado); **notação moderna dos números quânticos** (ℓ, não k de Sommerfeld), mesmo com imprecisão histórica, e glifo ℓ. Registrado no guia.
- Próximo: feedback de p08_rotulos–p11; o próximo trecho do roteiro 09.

## 2026-12-22 (2ª sessão) — Pauli (vídeo 09): elipses de Bohr e quantização de Sommerfeld (p04–p08)
- Feito: `cenas/06_pauli/elipses.py` com 5 modos: circ_elipse (p04), relatividade (p05), duas_linhas (p06), qual_elipse (p07), quantiza_k (p08). MP4 em `renders/06_pauli/`.
- Decisões (e por quê): círculo k = 2 ↔ subnível de cima e elipse k = 1 ↔ de baixo (coerente com a p03); a relatividade mostrada como quebra de degenerescência (mesmo a = mesma energia e período sem ela), brilho ∝ v² e queda 1 : 5 real (escala exagerada); p07: k contínuo em [1, 2] gera banda única, não dois picos (✗); p08 nova em vez de mexer na bs_21: o semieixo menor dourado trava nas alturas b = a·k/n e a escada n = 1..3 mostra k como número quântico.
- Problemas e soluções: o elétron saltava nas emendas (fase orbital zerava a cada cena): `T0` herda a fase. Fantasmas com k < 1 poluíam (setas fora da faixa): omitidos. `rm` é interativo no shell: usar `/bin/rm -f`.
- Preferências do Eudão: a quantização (novo número quântico) precisa aparecer explícita, não só sugerida.
- Próximo: feedback de p01–p08; trecho seguinte (órbitas inclinadas/camadas).

## 2026-12-22 — Pauli (vídeo 09): linhas duplas de Michelson (p01–p03)
- Feito: roteiro do vídeo 09 salvo em `docs/textos/09_pauli.txt`. `cenas/06_pauli/estrutura_fina.py` com `complexo` (p01), `lupa` (p02) e `dubleto` (p03, que substituiu a `desdobra`). Guia: regra de timing com folga, lupa/detalhe e perfil de linha.
- Decisões (e por quê): as duas figuras de referência do Eudão eram de Zeeman (Na D anômalo; 2p→1s com B). A linha dupla de Michelson é estrutura fina, sem campo, então usei Hα: perfil calculado (componentes de Sommerfeld + Doppler a 300 K). A p01 usa o neônio real como "átomo complexo", sem nome. A p03 é qualitativa (o n = 2 em dois subníveis, simétricos), com setas de emissão, e prepara a cena seguinte (círculo k = 2 × elipse k = 1).
- Problemas e soluções: a 1ª p03 (subníveis de Sommerfeld no n = 3 e no n = 2, com 3 setas) ficou confusa e foi refeita. Na emenda círculo → janela, o perfil vazava: agora é recortado pelo círculo (que sai) e pela janela (que entra), em crossfade.
- Preferências do Eudão: **estimar o tempo de cada animação e errar pelo excesso** (já no guia). Animações que emendam uma na outra. Limpeza: menos elementos, mesmo que perca componentes reais.
- Próximo: cena das elipses (o próximo parágrafo); feedback de p01–p03.

## 2026-12-19 — artes: velha teoria quântica e Sommerfeld + alunos
- Feito: `cenas/00_artes/velha_teoria_quantica.py` (PNG 3840×2160, transparente) e `sommerfeld_alunos.py` (MP4 de 16 s). No `estilo`: `caixa_alta()` (texto em caixa alta, pesos medium/light/heavy) e `render(..., fundo=False)`. Fotos novas em `referencias/*_foto.png`. Commit e1d99cd (as artes do dia 17 entraram junto).
- Decisões (e por quê): imagem estática para a velha teoria quântica (é um conceito, não um processo). Os quatro "retalhos" com suas regras convergem num "?" vazio: de onde vinham as regras? Linha do tempo ordinal. Na `sommerfeld_alunos`, layout em triângulo (orientador maior, no alto). Pauli entra deslizando (vem de Viena) e Heisenberg surge no lugar (já estava em Munique). Idades calculadas pelos nascimentos (Pauli e Heisenberg com 18 ao entrar).
- Problemas e soluções: a Avenir Next Heavy lê como black (recusada): o título passou a medium, maior. A Avenir Next não tem Light: usada a Avenir Light. Pauli e Heisenberg saíram enquadrados apertados demais: o recorte foi aberto em ~20% (o do Pauli está no limite da foto).
- Preferências do Eudão (já no guia): **artes sempre em 3840×2160 e com fundo transparente**; **todo texto fora das equações em CAIXA ALTA**, nunca bold, black ou itálico; retratos recortados só no rosto, mas com folga (cabelo e colarinho no círculo).
- Próximo: aprovação da `sommerfeld_alunos` reenquadrada; feedbacks antigos (11–15, 17–20b, 21–24).

## 2026-12-17 (fim) — artes: Rutherford × Bohr e mosaico dos thumbnails
- Feito: `cenas/05_sommerfeld/arte_rutherford_bohr.py` (PNG 1920×1080) e `cenas/00_artes/mosaico_thumbs.py` (MP4 de 8 s + PNG). As imagens estão em `referencias/` (fotos e thumbs convertidos de JPG para PNG, porque o cairo não lê JPG).
- Decisões (e por quê): retratos em duotom navy (paleta das animações, a pedido: "cores mais suaves, não precisa ser azul"). Motivo físico em cada lado (α de Rutherford em hipérboles reais; órbitas de Bohr). Mosaico em grade 3×3 de tiles 16:9 (o conjunto continua 16:9), com a marca no centro e fundo grafite da barra VERVE.
- Problemas e soluções: com d grande, as α saíam pelo topo do quadro (d = 80 px, desvios de 15–20°). Versão com alfa do mosaico (`--alfa`, ProRes 4444): o cairo guarda alfa pré-multiplicado e o ffmpeg espera alfa direto, então ele é desfeito por quadro.
- Preferências do Eudão: vinhetas com fundo transparente e espaço vazio para texto da edição, quando pedir.
- Próximo: feedback das artes e de 21–24.

## 2026-12-17 (noite) — Bohr–Sommerfeld, Zeeman/Stark e saltos espontâneos (cenas 21–24)
- Feito: `cenas/05_sommerfeld/` com `sommerfeld.py` (21 órbitas, 21b hélio), `zeeman_stark.py` (22 Zeeman, 23 Zeeman × Stark + figura 4K) e `saltos.py` (24). A 23 foi refeita a pedido, em versão qualitativa.
- Decisões (e por quê): escala a ∝ n, não n² (pedido do Eudão: clareza). Núcleo no foco das elipses (a figura da Wikipedia erra isso). Padrões Zeeman calculados (g de Landé + 3j², observação transversal) e Stark da Hα por diagonalização (15 componentes), em numpy, porque o venv não tem sympy nem scipy. Hélio clássico de 3 corpos integrado de verdade (Verlet; condição ligada achada por busca: semente 1, caso 33). Na 24, três átomos idênticos em vez de um, para o imprevisível se ver; as cascatas vêm de exponenciais + ramificação real (semente 34205, escolhida para que os três divirjam em cada rodada).
- Problemas e soluções: as rosetas saíam do quadro (núcleo fixo no centro, a = 80n). O tipógrafo come espaços (`rotulo` agora une palavras com `Esp`) e "≠" não é operador (Seq com Esp). O "α" da Avenir parece "a" (evitado).
- Preferências do Eudão: texto no vídeo em Avenir #6c6c6c liberado nessas cenas. Figuras-resumo devem ser **qualitativas e enxutas**, claras por si só (sem números, sem nomes de elementos, sem notas).
- Próximo: feedback de 21–24 (e das pendentes 11–20b); próxima parte da série.

## 2026-12-17 (tarde) — Bohr e o espectro do hidrogênio (cenas 17–20b)
- Feito: `cenas/04_bohr/bohr_espectro.py` com 17 `atomo_h`, 18 `formula`, 19 `balmer`, 19b `balmer_n1`, 19c `balmer_orbitas`, 20 `series` e 20b `series_rotulos`. Nó `Par` (parênteses altos) no `estilo.tipo`.
- Decisões (e por quê): R mostrado como me⁴/(8ε₀²h³c) ("fórmula puramente teórica"). Previsto × observado em duas faixas ligadas por guia, para mostrar a concordância. Séries em níveis horizontais, porque arcos com r ∝ n² não comportam n = 8. Escala log de |E| para as setas do infravermelho ficarem legíveis (declarada). Lyman em cinza-azulado, porque o violeta se confundia com Hδ.
- Problemas e soluções: a 19 omitia o n = 1 e o Eudão leu o n = 2 como fundamental (19b/19c corrigem). Na 19, o fóton atravessava a faixa observada (layout invertido). As linhas UV pontilhadas viravam borrão (cinza sólido, só até n = 12). O tipógrafo descarta " " (usar `Esp`). `rm` tem alias interativo: usar `/bin/rm -f`.
- Preferências do Eudão: rótulos que aparecem e somem para apresentar elementos; séries como na figura clássica (Eₙ à esquerda, n à direita, nomes em português e Avenir); dispensa a faixa de espectro (pouco útil); feixes de cada série simultâneos (animação enxuta).
- Próximo: feedback de 11–15 e 17–20b; próximo trecho do roteiro.

## 2026-12-17 — Bohr quantitativo: tipógrafo e cenas 9–15
- Feito: `estilo/tipo.py`, um mini-tipógrafo em cairo (frações, índices, cor/opacidade/brilho por termo, `voar` para termos que voam ou se transformam entre equações). Em `cenas/04_bohr/bohr_quant.py`: 9 raios (com e sem rótulos), 10 força, 11 momento, 12 raio, 11+12 fundidas (`momento_raio`), 13 estabilidade, 14 energia e 15 níveis. A 9 e a 10 foram aprovadas e commitadas (74881e0); a regra 2 do CLAUDE.md e o guia foram atualizados.
- Decisões (e por quê):
  - Avenir Next Medium, mais legível em vídeo que a Regular. Equação principal em 80 px (com 64 a metade direita ficava vazia).
  - Na 11+12, a ordem L → v → força → substituição mantém visíveis as duas fontes dos termos que voam.
  - Na 14, a soma das barras é feita por cancelamento opaco + cortina, sem misturar cores.
- Problemas e soluções:
  - O π da Avenir parece um "п": vem da Helvetica Neue Medium. A Avenir não tem "→": vem da STIX Two Math.
  - O eixo do "=" fica a 0,303 em. Frações vizinhas se encostavam (margem lateral). O "−" depois de "=" é unário.
  - No morfismo, o termo de origem crescia até virar um borrão: agora ele voa no próprio tamanho e o destino nasce em 60% e cresce.
  - O PATH sem `/opt/homebrew/bin` continua (contornado com export).
- Preferências do Eudão: **equações sempre em cinza #6c6c6c, sem colorido por termo** (destoava do vídeo dele); as cores ficam só nos elementos. As contas fluem sem pausa e sem explicação: a equação atual fica no centro vertical da metade direita, as anteriores somem, e o resultado aparece em evidência no fim. Ele prefere uma cadeia contínua a vídeos separados por passo.
- Próximo: feedback dele sobre 11+12, 13, 14 e 15; depois Balmer.

## 2026-12-16 — Bohr 1–6 com brilho
- Feito: `cenas/04_bohr/bohr_brilho.py` (herda de `bohr.py`, intocado) com as cenas 1–6 e 5a no estilo com brilho, a variante da 7 que abre do último quadro da 5 nova e a 6 com rótulos dos eixos e ticks (`momento_angular_rotulos`). 9 MP4s `*_brilho*.mp4` em `renders/04_bohr/`.
- Decisões (e por quê): mesmos tempos e geometria, para as âncoras do ROTEIROS continuarem valendo. Órbita clássica continua pontilhada (sólido colorido = estacionária). O elétron que irradia acende em teal. Elétron e núcleo sem halo permanente, iguais aos da 7 e da 8. Reaparecimento sem fóton só com brilho suave, para não sugerir emissão. Arquivo novo em vez de editar o `bohr.py` (regra 6).
- Problemas e soluções: a 7 abria com as órbitas pontilhadas da 5 antiga e o corte dava salto (resolvido na variante), e o rastro faltava no quadro 0 (resolvido com o primeiro segmento nascendo antes de t = 0). A Avenir Next não tem "₀", então o subscrito é desenhado à mão. No shell retomado o PATH perdeu `/opt/homebrew/bin` (contornado com export).
- Preferências do Eudão: "glamour" também nas cenas de base, para ficarem mais atraentes e nítidas. Aceita texto no vídeo pontualmente (gráfico da 6), em fonte tipo Avenir.
- Próximo: próximo trecho do roteiro de Bohr (linhas espectrais/Balmer, a confirmar).

## 2026-12-16 — Modelo de Bohr (10 animações)
- Feito: `cenas/04_bohr/bohr.py` com 10 modos (colapso, sem_radiacao, orbitas_permitidas, estabilidade, estacionarias, argumento_circular, momento_angular, transicoes, delta_E). Novos elementos no `estilo`: órbita (inclusive em perspectiva), frentes de emissão, rastro curvo, trajetória, eixos/tick/ponto/curva, seta curva, além da família com brilho (brilho, estouro e implosão, halo_traco, orbita_estacionaria, nivel, seta_brilho, `packet(glow)`, `COR_NIVEL`). `ferramentas/equacao.py` (equações em PNG/SVG para a edição).
- Decisões (e por quê): decompor cada trecho em informações, com uma ou mais animações por informação, e reaproveitar as já feitas quando houver redundância (regra no CLAUDE.md). Textos sempre à parte, com âncora e tempo. Sem imagem de de Broglie antes do roteiro chegar lá (anacronismo). Trocas de órbita sem fóton por fade (estados, não saltos). Cor por número quântico, igual em todas as cenas. Diagrama de níveis a 255 px/eV (a escala do fotoelétrico).
- Problemas e soluções: a 5 teve três versões (laço entre nós confundia; contraste com emissão trazia informação demais) e acabou como "só definir órbita estacionária", com o argumento circular numa 5a (órbita como laço + rótulos). Misturar a cor do fóton com a da órbita ficou encardido: o realce é só um halo por cima. Prévias: frentes coincidindo com órbitas estacionárias e espirais "pousando" nelas foram corrigidas.
- Preferências do Eudão: a animação deve trazer só a informação do roteiro, nada além; o ponto alto (transições) pede mais estilo ("glamour"): órbitas e níveis grossos e coloridos, estouros, setas com brilho. Economizar tokens: alerta de contexto longo e prévias menores (CLAUDE.md).
- Próximo: próximo trecho do roteiro; sessão nova (esta ficou longa).

## 2026-12-16 — Repo criado
- Feito: repo `verve-animacoes` montado a partir das animações feitas no chat (Einstein, fotoelétrico, Compton); pacote `estilo/`, guia de estilo, CLAUDE.md, skills de sessão e hooks sonoros; push para github.com/fileti-fileti/verve-animacoes (privado, SSH).
- Decisões (e por quê): repo numa subpasta `animacoes/` dentro de `Regulares` para o git não misturar com vídeos pesados; MP4s fora do git (backup pela pasta Regulares); Claude Code usa `.venv/bin/python` porque o shell dele não ativa o venv.
- Preferências do Eudão sobre o visual: fundo branco, sem texto/equações no vídeo (entram na edição), sem caixas destacando figuras, elegância e consistência entre animações, rigor físico com exageros declarados.
- Próximo: validar o fluxo com uma prévia do `compton.py angulos` e seguir com os próximos trechos do roteiro.
