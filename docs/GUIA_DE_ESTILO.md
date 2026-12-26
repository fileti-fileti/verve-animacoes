# Guia de estilo — animações de física quântica (série Einstein / fotoelétrico / Compton)

Implementado no pacote `estilo/` (`from estilo import *`). Scripts de referência em `cenas/`.
Objetivo: animações novas idênticas em linguagem visual às já feitas.

## 1. Princípios
- **Fundo branco, sem texto, sem equações e sem rótulos dentro do vídeo**, salvo pedido. Textos e legendas entram depois, na edição. Fundo transparente só quando o Eudão pedir (`.mov` com alfa, pesado; ex.: p11, com pontilhados finos que sumiriam no branco sobre o fundo do vídeo). Numa cena com alfa, nada de pintar branco para tapar elementos (fica opaco): use recorte ou `OPERATOR_CLEAR`.
- **Minimalismo elegante:** poucos elementos, traço limpo, cantos arredondados, sombras suaves, nada de "caixas" decorativas em volta dos elementos. Só desenhe uma caixa quando ela for objeto físico (recipiente, placa de metal, amostra).
- **Rigor físico real:** cinemática e escalas calculadas (Compton relativístico, K = hν − W, v ∝ √K, inclinação h etc.). Quando algo precisar ser exagerado para ficar visível, a escolha é documentada (ex.: λ = 2λc no Compton).
- **Comparação lado a lado:** painéis lado a lado no mesmo quadro, com elementos em escala idêntica, para o olho comparar direto. O divisor é no máximo um filete vertical em navy com 15% de opacidade, ou só o espaço vazio.
- **Figuras-resumo e comparativos:** qualitativos e enxutos, claros por si só: sem números, sem nomes de elementos e sem notas. O detalhe quantitativo vai numa cena própria.
- **Narrativa temporal:** cada animação tem fases (entrada → evento → consequência → síntese, como a reta/curva ou o triângulo de vetores) e termina com 2–4 s de quadro parado para narração.

## 2. Formato técnico
- Quadro de 1920×1080 a 30 fps (quadrado de 1080×1080 nas caixas de gás/fótons). `render()` decide pela extensão: **`.mp4` = H.264 CRF 16, `-preset veryfast`, yuv420p, `+faststart`, fundo branco (padrão)**; `.mov` = ProRes 4444 com alfa, só sob pedido (`yuva444p`, alfa desmultiplicado do cairo, `-qscale:v 11`, alfa de 8 bits: ~6 MB/s, PSNR ~60 dB contra o ProRes padrão; o Premiere importa direto). Prévias PNG saem com fundo branco (`fundo=False` para transparente; a folha mostra o alfa sobre cinza).
- Desenho em **pycairo** com antialias BEST. Os frames vão direto por pipe ao ffmpeg (rawvideo bgra), sem salvar PNG por frame.
- Escreve em `.part.mov`/`.part.mp4` e renomeia ao terminar.
- Duração típica de 14–34 s.
- **Timing com folga (pedido do Eudão):** estimar a duração de cada fase pela narração e, na dúvida, errar pelo excesso (fases mais longas, 3–5 s de quadro parado no fim). Cortar na edição é fácil; esticar não.
- **Artes estáticas (figuras, ilustrações): sempre 3840×2160** (16:9) e **com fundo transparente** (PNG com alfa: `render(..., fundo=False)`, sem pintar fundo na cena), salvo pedido diferente. Conferir a prévia composta sobre cinza. Desenhar em 1920×1080 lógicos com `cr.scale(2, 2)`; prévia com `--prev` em 1920×1080. Modelo: `cenas/00_artes/velha_teoria_quantica.py`.
- Antes do render completo: 2–3 frames-teste (`--frames t1,t2`) nos momentos mais cheios, conferidos visualmente.

## 3. Paleta
| Papel | Cor |
|---|---|
| Navy (traços estruturais, elétrons, eixos, paredes) | `#14395b` |
| Azuis de partículas/átomos (sorteados) | `#14395b`, `#1f6f9c`, `#2a9bc4`, `#7fcdea`, `#b7e3f3`, `#4c8fb0` |
| Teal (fótons "genéricos"/feixe coerente) | `#2a9bc4` |
| Dourado de destaque (setas de transição, sinais) | `#d9a62e` |
| Preenchimento de placas/metal/amostra | `#eaf0f5` (metal 2 alternativo: `#f3eee4`) |
| Íons/núcleos: preenchimento / borda | `#bcdcec` / `#4c8fb0` |
| Sombra suave | `#8fa6b6` a 22% de opacidade, deslocada (+2/+3, +3/+4 px) |
| Fóton vermelho / amarelo / azul | `#d8433b` / `#e2a50f` / `#2f63cf` |
| Raio X (cor fixa, para não sugerir luz visível) | `#5b3fc4` |
| Espectro contínuo (quando a cor = λ real) | função `wl_rgb(λ)`: Bruton, escurecida para fundo branco, amarelos puxados para âmbar (nunca oliva) |

## 4. Vocabulário visual (elementos e medidas padrão)
- **Elétron:** disco navy de raio 9,5 px com borda branca de 2 px. No close-up, escala ×1,3 a ×1,9.
- **Átomo/partícula de gás:** discos de raio 15–32 px nas cores azuis, com borda branca de 0,8–2,2 px e sombra suave.
- **Íon/núcleo:** disco de raio 21 px, preenchimento `#bcdcec` e borda `#4c8fb0` de 2,4 px, com sombra.
- **Fóton (pacote de onda):** curva = envelope gaussiano × cosseno. Comprimento L = 150 px, amplitude A = 17 px, σ = 0,26·L, traço de 4,6 px com pontas e junções arredondadas.
  - O comprimento de onda do desenho codifica a física: vermelho 46 px, amarelo 33 px, azul 24 px, ou λ_px ∝ λ.
  - O formato é rígido, porque no vácuo v_fase = v_grupo.
- **Onda contínua clássica:** senoide longa num único traço, com degradê de transparência nas pontas. A versão "quântica" usa várias senoides superpostas, de λ, fase e amplitude diferentes, em tons de azul.
- **Reemissão clássica:** anéis concêntricos espaçados de λ, com opacidade caindo com o raio.
- **Órbita (`orbita`):** círculo pontilhado navy (3/7, 2 px, 42%). O contínuo clássico de órbitas usa traço sólido de 1,4 px a ~13%.
- **Emissão de carga acelerada (`frentes`):** anéis teal centrados no núcleo, nascendo no raio do elétron, um por período orbital (λ = c·T). Espessura e opacidade crescem com a potência.
- **Aceleração centrípeta:** seta dourada do elétron para o núcleo, com ~64 px.
- **Elétron em órbita:** `rastro_curvo` (o rastro padrão, ao longo do arco dos últimos 0,24 s) e `trajetoria` (caminho já percorrido, traço fino a ~12%).
- **Órbita em perspectiva:** `orbita(..., k=0.30)`, uma elipse. O vetor L sai do núcleo na vertical, em navy de 5 px com ponta de 20, como os vetores de momento. Quando quantizado, ganha ticks transversais a cada ħ.
- **Estados quantizados alternados:** troca por crossfade de 0,6 s, nunca por movimento, para não sugerir salto (salto = emissão de fóton).
- **Seta curva (`seta_curva`):** dourada, de 4 px, para ligar elementos ao longo de um arco.
- **Órbitas estacionárias:** pontilhadas, de 2,8 px a 90%, sobre o contínuo fino de órbitas clássicas (1,4 px a 13%). A troca entre elas é feita com o elétron sumindo e reaparecendo (fade de 0,4 s, 0,2 s vazio, reaparece crescendo de 0,6 para 1), nunca em movimento.
- **Raciocínio circular:** o resto do quadro esmaece para 45%, duas marcas douradas radiais (36 px, 5 px) recebem os rótulos e um arco dourado com seta (6 px, cauda em degradê) gira junto com o elétron. Cada marca pulsa (mais grossa + `flash` dourado) quando o arco passa.
- **Transição entre órbitas:** o elétron some e reaparece, como nas órbitas estacionárias. Na absorção, o fóton chega ao elétron, há um `flash` na cor do fóton e o elétron reaparece na órbita de cima. Na emissão, há um `flash` no ponto da órbita de cima, o fóton sai na direção radial e o elétron reaparece na de baixo. No close-up do átomo, os fótons andam a 380 px/s, com λ_px = 46·λ/700 nm e cor `wl_rgb(λ)`.
- **Diagrama de níveis do átomo:** níveis navy de 4 px, E = 0 tracejado (10/9, 45%) e escala de 255 px/eV, a do fotoelétrico. A seta de ΔE fica na cor do fóton (4,6 px) e o elétron é um `ponto` sobre o nível, deslocado 30 px da seta.
- **Cenas de destaque (versão com brilho, `bohr_7` e `bohr_8`):** usam `orbita_estacionaria` e `nivel` (sólidos, 4–5 px, com halo). A cor é do **número quântico**, igual em todas as cenas (`COR_NIVEL`): n = 1 `#14395b`, 2 `#1f6f9c`, 3 `#2a9bc4`, 4 `#7fcdea`, 5 `#b7e3f3`. **Emissão:** antecipação (`brilho` crescendo no elétron e `halo_traco` na cor do fóton na órbita e no nível de partida), estouro (`brilho` + `estouro` + dois `flash`), fóton com `packet(..., glow=1)` e pulso em halo na órbita e no nível de chegada. **Absorção:** o fóton chega com halo, há uma implosão (`estouro(..., inverso=True)` + `brilho` que se contrai) e o elétron reaparece em cima, com pulso. No diagrama, `seta_brilho` na cor do fóton com cabeça luminosa: desce na emissão, soltando um fóton ondulado, e sobe na absorção, depois que o fóton ondulado chega. Nunca misturar a cor do fóton com a cor da órbita (fica encardido): o realce é sempre um halo por cima.
- **Brilho em cenas sem transição (Bohr 1–6, `bohr_brilho.py`):** a órbita clássica (não estacionária) continua **pontilhada**, porque sólido e colorido significa estado estacionário. Quando a órbita vira estacionária, ela passa de pontilhada a sólida com um pulso de halo. Carga que irradia: frentes com halo e `brilho` teal no elétron, com intensidade ∝ potência (comprimida). O choque com o núcleo é um estouro teal. Na troca de órbita sem fóton, o elétron reaparece só com um `brilho` suave na cor da órbita, sem estouro. Elétron e núcleo nunca ganham halo permanente. Setas (aceleração, L) usam `seta_brilho`, e pontos de gráfico ligados a um n usam a cor `COR_NIVEL[n]`.
- **Equações e rótulos dentro do vídeo (só quando o Eudão pedir): `estilo.tipo`.**
  - Fonte Avenir Next Medium, com letras em itálico e números, π e operadores em pé. O π vem da Helvetica Neue Medium (o da Avenir parece um "п") e a "→" vem da STIX Two Math (a Avenir não tem). Outros glifos ausentes entram em `FONTE_GLIFO`, no `tipo.py`. O subscrito é desenhado à mão, porque a fonte não tem "₀".
  - **Cor única `#6c6c6c`** (`CINZA_EQ`, a mesma das equações da edição). Não há colorido por termo: a ligação com o desenho vem do tempo (quando um termo chega, o vetor ou elemento correspondente pulsa).
  - Parênteses que cobrem frações: `Par(conteudo)` (glifo esticado na vertical).
  - Corpo de 80 px na equação principal e 52 px nos rótulos e nas equações secundárias. O eixo (y) é o meio do "=".
  - Layout: o átomo à esquerda e as equações à direita (eixo x ≈ 1420).
  - Cadeia de equações (preferência do Eudão): as contas fluem sem pausa (quem quiser acompanhar pausa o vídeo). A equação atual fica centrada na vertical da metade direita, e as anteriores sobem e somem.
  - Movimento: o termo entra subindo 10 px com fade, ou voa de uma equação para a outra (`voar`): o mesmo símbolo só translada, e um termo diferente se transforma no caminho (a origem some e o destino nasce em 60% e cresce). Uma equação já usada esmaece para ~38%, e o destaque é um brilho curto (`glow`) em pulso.
- **Texto das artes e das cenas novas (pedido do Eudão, 2026-12-19):** fora das equações, **tudo em CAIXA ALTA** com `caixa_alta()` (`estilo/tipo.py`).
  - Nunca bold, black ou itálico. Os pesos são `medium` (Avenir Next Medium: títulos, maiores, ênfase e nomes) e `light` (Avenir Light: subtítulos e notas de rodapé). A Avenir Next Heavy lê como black e foi recusada no título. O `heavy` (Avenir Heavy clássica) fica só para destaque pontual, com cautela.
  - Espaçamento entre letras de 0,05–0,12 em (mais aberto no light). Cores: navy em título e nomes; cinza `#6c6c6c` no resto.
  - As equações continuam no `Equacao` (letras em itálico).
- **Retratos:** foto em duotom navy (`duotom` em `arte_rutherford_bohr.py`), recorte circular **só no rosto, mas com folga** (cabelo e colarinho dentro do círculo; um recorte apertado demais foi recusado), aro dourado com brilho e sombra suave. As fotos ficam em `referencias/*_foto.png`.
- **Rótulos antigos (exceção da cena 6):** Avenir Next navy, com símbolos em itálico e números em pé. O eixo usa 46 px e os ticks 34 px. O subscrito é desenhado à mão (62% do tamanho, rebaixado), porque a fonte não tem "₀". A função `rotulo` está em `cenas/04_bohr/bohr_brilho.py`; se o uso se repetir, deve ir para o `estilo`.
- **Gráficos no `estilo`:** `eixos`, `tick`, `ponto` (`vazio=True` para ponto nulo) e `curva` (`dash=(12, 10)` para extrapolação, `(3, 8)` para guias).
- **Espectro de linhas (`bohr_espectro.py`, cena 19):** λ linear (3,5 px/nm), faixa com o espectro contínuo a 7% como fundo. Linhas visíveis em `wl_rgb(λ)` (5 px, com brilho) e linhas fora do visível em cinza claro `#a9b3bc` (2,5 px, sem brilho). Previsto × observado em duas faixas empilhadas, ligadas por guia pontilhada.
- **Séries espectrais (`bohr_20b`, formato preferido do Eudão):** níveis horizontais (não arcos) em escala log de |E|, com Eₙ à esquerda, "n = …" à direita e "série de …" em Avenir sob cada feixe. Cada série é um feixe de setas descendo ao mesmo tempo. Cores: Balmer em `wl_rgb(λ)` (UV em `#a9b3bc`), Lyman `#55657d` (UV, cinza-azulado para não parecer violeta visível) e infravermelho em tons terrosos: Paschen `#a3323f`, Brackett `#c2603a`, Pfund `#d9a62e`, Humphrey `#8b6b4f`. Sem faixa de espectro embaixo (o Eudão achou pouco útil).
- **Órbitas de Sommerfeld (`cenas/05_sommerfeld/sommerfeld.py`):** elipses com o núcleo **no foco**, mesmo a para o mesmo n, b/a = k/n, cor `COR_NIVEL[n]`. A elipse nasce como cópia do círculo que se achata. Precessão em roseta exagerada (60°/volta para k = 1, ∝ 1/k²), com o caminho acumulado em traço fino (1,6 px a 30%). Escala a = 80·n (não n², por clareza).
- **Desdobramento de linhas (Zeeman/Stark, `zeeman_stark.py`):** subníveis em navy (`nivel`), y = y0 − s·g·m·B. A seta de transição fica alinhada em x com a sua linha na faixa, e o comprimento da seta é a energia. As faixas do espectro são janelas ampliadas (rrect de raio 12, tom da linha a 7% ou `BOX_TINT`), com as linhas na cor do λ e altura ∝ √I. Veredito com marcas desenhadas: ✓ teal, ✗ vermelho `#d8433b` (7 px, com brilho).
- **Saltos espontâneos (`saltos.py`):** vários átomos idênticos lado a lado, para mostrar que o instante e o destino são aleatórios. As esperas são exponenciais e os destinos seguem as razões de ramificação reais. Fótons UV em `#55657d` e IV em `#a3323f`, com λ do pacote limitado a 14–70 px.
- **Detalhe ampliado (lupa, `06_pauli/estrutura_fina.py`):** círculo pequeno navy (3 px) sobre o elemento, ligado por duas tangentes finas (navy a 22%) a um círculo grande (aro navy de 4 px, sombra, tom da linha a 7%). O zoom dentro dele é contínuo (M exponencial), nunca um corte. Para emendar na cena seguinte, o círculo desce e se transforma na janela (`janela`) por crossfade de recorte.
- **Perfil de linha (estrutura fina):** curva na cor da linha (4,5 px, com brilho) sobre preenchimento a 16% e base pontilhada; perfis reais (componentes + Doppler), normalizados pelo pico. Setas de transição alinhadas em x com o pico que produzem.
- **Quantização da elipse (`elipses.py quantiza_k`):** semieixo menor em segmento dourado (3,5 px, ponto de raio 6 na ponta) a partir do centro da elipse; alturas permitidas b = a·k/n em guias pontilhadas navy (3/8, 60%). Emendas entre cenas herdam a fase orbital (`T0`) para o elétron não saltar.
- **Campos externos (`06_pauli/campos.py`):** eletroímã em C (`SLAB` com borda navy, bobina em espiras cobre `#c2803a`) e capacitor (duas `metal_slab`); linhas de campo navy a 45% (2,4 px) com ponta no meio; o campo liga em rampa e o desdobramento cresce junto (∝ B, ou ∝ E² no Stark quadrático). Guia pontilhada na posição da linha sem campo.
- **Órbita inclinada em 3D (`inclinacao_B`):** câmera elevada 18°, metade de trás da órbita a 40%, vetor L navy em `seta_brilho`, eixo do campo tracejado pelo núcleo com ticks nas projeções permitidas e a projeção de L em segmento dourado. Estados quantizados por crossfade; síntese com todas as orientações em fantasma (22%).
- **Diagrama de Grotrian (`validacao.py`):** colunas por ℓ, níveis de Bohr tracejados, subníveis descendo deles; saltos permitidos em seta diagonal na cor da linha (crescem em 0,7 s, flash na chegada, ficam a 55%); salto proibido em seta tracejada navy com ✗. Cada salto acende um bastão na janela; o alargamento Doppler transforma os bastões no perfil observado.
- **Árvore de níveis (`06_pauli/numeros.py`):** colunas n → ℓ → m_ℓ lado a lado, cada nível ligado aos filhos por pontilhado navy (1,4–1,6 px, 30–35%); o desdobramento cresce em rampa a partir do nível pai; o estado atual do átomo ganha `halo_traco` na sua linha. Cabeçalhos das colunas com o símbolo e valores ao lado das linhas.
- **Rótulos nas cenas do vídeo 09 (pedido do Eudão):** só os rótulos essenciais (vetores com setinha sobre a letra: L⃗, B⃗; θ; mħ; eixo E; m = …; ℓ = …; n = …), sem fórmulas quando ele não pedir. **Números quânticos na notação moderna**: ℓ (glifo ℓ, não l), com ℓ = k − 1 = 0…n − 1, mesmo nas cenas de Sommerfeld. **Correção pedida pelo Eudão sobrescreve o MP4 original (mesmo nome)**: nada de `*_rotulos`, `_v2` etc. ao lado do antigo (pedido de 2026-12-22).
- **Previsto × medido num perfil (`anomalias.py halfa_menor`):** o previsto fica em fantasma (2,4 px a 32%) com guias pontilhadas nos picos e cota dupla navy tracejada; o medido em traço cheio, com cota dourada (4 px, brilho) que acompanha os picos ao vivo.
- **Painéis de números quânticos (`quatro_numeros.py`):** um painel por número (480 px), cabeçalho em `estilo.tipo` (64 px), síntese com os outros valores em fantasma. **Destaque quando o número é citado: pulso de brilho na órbita e no cabeçalho (~2 s), com todos os painéis sólidos** (pedido do Eudão: nada de esmaecer painéis por longos trechos). O número sem geometria (j) é mostrado com a órbita idêntica e só o nível se dividindo.
- **Molécula/órbita de dois centros (`06_pauli/h2_ionizada.py`):** órbita clássica integrada de verdade (RK4 adaptativo, energia conservada), caminho acumulado em `traco_brilho` navy fino (2 px, 42%); a troca de órbita de Bohr para a órbita nova é uma fusão de 0,6 s, sem salto. **Trajetórias não podem derivar volta a volta nem passar irrealisticamente perto do núcleo** (pedido do Eudão): escolher órbitas quase periódicas, a ≥ ~0,5 a₀ dos núcleos.
- **Átomo 3D e camadas (`06_pauli/camadas.py`):** projeção ortográfica à mão (azimute ψ em torno da vertical + elevação φ; sem motor 3D). Metade de trás das órbitas a 40%, elétrons de trás antes do núcleo. A profundidade vem da câmera: giro lento (14°/s) e, para mostrar que algo é plano, a câmera baixa até ~3° (vira linha). Troca de orientação por slerp do referencial da órbita, escalonada. Casca = esfera translúcida (degradê radial, borda mais forte, cor `COR_NIVEL[n]`); para dizer que não é parede, o preenchimento some e a borda vira tracejada, e órbitas fantasmas de mesmo a (1,5 px, 22%) mostram o envelope.
- **Estados por camada (`06_pauli/stoner.py`):** cada nível n com um quadrado n×n de células (rrect r = 10, tom `COR_NIVEL[n]` a 8%, borda 35%), dois lugares por célula (anel navy vazio → elétron); casca cheia = pulso de halo na casca, no nível e nas células. Subníveis: o quadrado se decompõe em "L"s de 1, 3, 5 células (ℓ = 0, 1, 2; halo dourado), que viram fileiras de 2ℓ + 1 células em subníveis (cor continua sendo a do n). Camada como "região": a casca engrossa (degradê mais largo, borda some) e os elétrons vagam em direção e raio.
- **Tabela periódica e valência (`06_pauli/valencia.py`):** tabela de 18 colunas desenhada (células rrect r = 9, `BOX_TINT`, borda navy a 22%, símbolos em `estilo.tipo` cinza 27 px); linhas fora de foco a 42%. Célula acesa = tom `COR_NIVEL[linha]` a 16%; coluna em destaque = halo dourado. Átomo de Bohr **plano** (anéis `orbita_estacionaria` na cor do n, lugares fixos girando devagar) para química/valência; caroço esmaece para ~38% e o elétron de valência ganha `brilho` dourado.
- **Conjuntos de números quânticos (`06_pauli/exclusao.py`):** diagrama de células (trio (n, ℓ, m_ℓ) acima da célula, ±½ empilhado sob cada lugar) + tabela de conjuntos com colunas alinhadas (n, ℓ, m_ℓ, m_s), 44 px, ½ numa linha só, um elétron à esquerda de cada linha. Correspondência por fios dourados pontilhados (2,6 px) do número à letra; os números voam do diagrama para a linha. Conflito = colchete dourado ligando as duas linhas iguais + ✗; correção = os números da linha se transformam (crossfade subindo 14 px) + ✓.
- **Absorção/colisão:** anel que se expande de 8 a ~46 px de raio em 0,45 s e some, na cor do fóton.
- **Elétron ejetado:** se move em linha reta com rastro em degradê (comprimento = v·0,24 s, opacidade de 45%) e some perto da borda. Um elétron novo reaparece no lugar, em fade-in com leve crescimento de escala.
- **Feixe de luz:** faixa translúcida na cor do fóton, com degradê ao longo do caminho. A opacidade codifica a intensidade (0,07 fraca, 0,12 média, 0,22 forte).
- **Placa de metal:** retângulo arredondado (raio 16), preenchimento `#eaf0f5` e borda navy de 4 px, com íons em duas fileiras e elétrons livres se agitando (amplitude 3–6 px, fases aleatórias).
- **Recipiente:** quadrado arredondado (raio 30), preenchimento `#f4f8fb` e borda navy de 7 px. O conteúdo fica recortado no interior.
- **Diagrama de energia:** o metal é a caixa até E_F, com a parede da barreira em navy de 4 px subindo até E_vac e o nível de vácuo sólido para fora.
  - Sobre o metal, a referência de E_vac é tracejada (10/9, navy a 45%).
  - A cota de W é uma seta dupla navy à esquerda.
  - hν é uma seta na cor do fóton. A parte acima de E_vac (o K) ganha uma faixa translúcida de 22%.
- **Gráficos:** eixos navy de 3,5 px com pontas de seta e ticks discretos, sem números. Os pontos são discos de raio 9,5 com borda branca; pontos "nulos" (abaixo do limiar) são círculos vazios.
  - Retas e curvas teóricas: navy de 4 px. Extrapolação: tracejado 12/10.
  - Guias de ligação: pontilhado 3/7–8 a ~50%.
  - Quando dá, a escala é a mesma do diagrama vizinho (mesmos px/eV, eixo K = 0 alinhado ao nível de vácuo).

## 5. Movimento
- Todo surgimento e desaparecimento usa `smooth()` (smoothstep), sem cortes secos. Os fótons entram com fade nos primeiros ~30% do caminho.
- Velocidades típicas: fótons a 720–820 px/s; no close-up, 300–400 px/s.
- A velocidade dos elétrons vem da física (√K, ou relativística v/c = |pₑ|/(1+K)).
- Reflexões em paredes são especulares, pelo "dobramento" das coordenadas (fold). O gás usa colisões elásticas reais entre discos, com massa ∝ r².
- Eventos repetidos têm cadência regular com jitter. Nos painéis lado a lado, a cadência é sincronizada quando a comparação exige.
- Morfismos (ex.: troca de metal) duram ~1,6 s com smoothstep. Os elementos antigos ficam esmaecidos (~45%), não somem.

## 6. Física de referência usada
- **Fotoelétrico:** W = 1,9 eV (perto do césio) e 2,6 eV. Fótons a 700/580/450 nm = 1,77/2,14/2,76 eV. Escala de 180–255 px/eV. h = 4,1357×10⁻¹⁵ eV·s.
- **Compton:** λ′ = λ + λc(1 − cos θ), com λ = 2λc (~4,9 pm, ~255 keV), para o efeito ficar visível. Compton real (Mo Kα, 71 pm) dá ~7%.
  - Recuo: pₑ = p − p′, Kₑ = 1/λ − 1/λ′ e v/c = |pₑ|/(1+Kₑ), em unidades de λc e mₑc.

## 7. Entregáveis por pedido
- MP4 (render único; MOV com alfa se pedido) + o script `.py`. Correção sobrescreve o arquivo original (mesmo nome).
- No chat: um roteiro com os tempos (o que acontece e quando) e as coordenadas-âncora em px para encaixar rótulos e equações na edição.
- Ressalvas de rigor ditas de forma explícita (o que foi exagerado e por quê).
- Opcionais sob pedido: fundo transparente (`.mov` ProRes 4444 com alfa), loop perfeito, versão lado a lado combinada.

## 8. Animações já feitas (referência)
| Arquivo | Script | Conteúdo |
|---|---|---|
| caixa_atomos / caixa_fotons / lado_a_lado | 01_einstein/caixas.py | Gás de átomos × feixe coerente de fótons em caixas |
| fotoeletrico_intensidade | foto.py | Fraca × forte (mesma cor): mais elétrons, mesma velocidade |
| fotoeletrico_frequencia | foto.py | Vermelho/amarelo/azul com a mesma taxa |
| fotoeletrico_vermelho_vs_azul | foto.py | Vermelho intenso não ejeta; azul fraco ejeta rápido |
| fotoeletrico_energia | energia.py | Diagrama de energia, 3 cores, K = hν − W |
| fotoeletrico_funcao_trabalho | trabalho.py | Poço + gráfico K×ν ao vivo, 2 metais, inclinação h, intercepto −W |
| compton_1_experimento | compton.py setup | Raios X em bloco leve, a maioria atravessa e alguns espalham |
| compton_2_colisao | compton.py colisao | Choque único + triângulo p = p′ + pₑ |
| compton_3_angulo | compton.py angulos | Anel de detectores + curva Δλ(θ) |
| compton_4_onda_vs_particula | compton.py onda_particula | Thomson clássico (anéis, mesmo λ) × Compton (eventos, recuo, λ maior) |
| bohr_1_colapso | bohr.py colapso | Átomo de Rutherford: carga acelerada irradia e cai em espiral |
| bohr_2_sem_radiacao | bohr.py sem_radiacao | Clássico × 1º postulado de Bohr: mesma aceleração, sem emissão |
| bohr_3_orbitas_permitidas | bohr.py orbitas_permitidas | Contínuo de órbitas → só n = 1, 2, 3 (r ∝ n²) |
| bohr_4_estabilidade | bohr.py estabilidade | Síntese: colapso clássico × átomo de Bohr estável |
| bohr_5_orbitas_estacionarias | bohr.py estacionarias | Órbitas estacionárias n = 1, 2, 3 no meio do contínuo; o elétron só ocupa essas |
| bohr_5a_argumento_circular | bohr.py argumento_circular | A órbita n = 2 como laço: arco dourado gira com o elétron e pulsa em duas marcas (rótulos na edição) |
| bohr_6_momento_angular | bohr.py momento_angular | L contínuo (r ∝ L²) → L = nħ, r = n²a₀; vetor L e gráfico r × L |
| bohr_7_transicoes | bohr.py transicoes | Absorção 2→3 e emissão 3→2 com fóton de 656 nm; sem emissão em órbita |
| bohr_8_delta_E | bohr.py delta_E | Átomo + diagrama de níveis: 3→2 (656 nm) × 4→2 (486 nm), ΔE = hf |
| bohr_{1..6,5a}_*_brilho | bohr_brilho.py (mesmos modos) | Cenas 1–6 e 5a no estilo com brilho (mesmos tempos) |
| bohr_6_momento_angular_brilho_rotulos | bohr_brilho.py momento_angular_rotulos | A 6 com rótulos dos eixos e ticks em Avenir Next |
| bohr_7_transicoes_brilho | bohr_brilho.py transicoes | A 7 abrindo do último quadro da 5 com brilho |
| bohr_9_raios (+ _sem_rotulos) | bohr_quant.py raios | Órbitas n = 1, 2, 3 e raios r₁, r₂, r₃ crescendo em leque |
| bohr_10_forca | bohr_quant.py forca | F = ma → força de Coulomb = m v²/r, termos voando (equações no vídeo) |
| bohr_11_momento_raio | bohr_quant.py momento_raio | Cadeia de 15 s: L = nħ → v → substituição → r = a₀n²; órbitas a₀, 4a₀, 9a₀ |
| bohr_13_estabilidade | bohr_quant.py estabilidade | A 4 com brilho + n = 1 em destaque: n = 0 → r = 0; n = 1 → r₁ = a₀ |
| bohr_14_energia | bohr_quant.py energia | Barras K, U e E (virial) e E = −(1/8πε₀)e²/r |
| bohr_15_niveis | bohr_quant.py niveis | Eₙ = −13,6 eV/n²; átomo n = 1..4 + diagrama de níveis |
| bohr_17_atomo_h | bohr_espectro.py atomo_h | Átomo de H: núcleo + elétron em n = 1, rótulos que somem |
| bohr_18_formula | bohr_espectro.py formula | Cadeia ΔE = hf → 1/λ = R(1/n_f² − 1/nᵢ²), R = me⁴/8ε₀²h³c |
| bohr_19_balmer | bohr_espectro.py balmer | Níveis + espectro: 3,4,5,6 → 2, previsto × observado, UV em cinza |
| bohr_19b_balmer_n1 | bohr_espectro.py balmer_n1 | A 19 com n = 1 no quadro (63 px/eV): Balmer termina no 2º nível |
| bohr_19c_balmer_orbitas | bohr_espectro.py balmer_orbitas | A 19b com setor de órbitas (r = a₀n²) e setas radiais n → 2 |
| bohr_20_series | bohr_espectro.py series | Séries Lyman–Humphrey em feixes; níveis em escala log de |E| + espectro UV/visível/IV |
| bohr_20b_series_rotulos | bohr_espectro.py series_rotulos | A 20 sem a faixa, com Eₙ, n e nomes das séries em Avenir |
| bs_21_orbitas | 05_sommerfeld/sommerfeld.py orbitas | Círculos de Bohr → elipses de Sommerfeld → rosetas (emaranhado) |
| bs_21b_helio | sommerfeld.py helio | H (roseta regular) × He clássico de 3 corpos (caos) |
| bs_22_zeeman | zeeman_stark.py zeeman | Zeeman normal (Cd, 3 linhas ✓) × anômalo (Na D, previsto 3+3, observado 6+4 ✗) |
| bs_23_zeeman_stark (+ _figura.png) | zeeman_stark.py zeeman_stark / figura | Qualitativo: ímã × placas, linha A abre como previsto ✓, linha B não ✗ |
| velha_teoria_quantica.png (4K) | 00_artes/velha_teoria_quantica.py | Planck, Einstein, Bohr e Sommerfeld: retratos, esquemas, E = nhf e L = nħ, regras convergindo num "?" |
| bs_24_saltos | saltos.py | 3 átomos idênticos: mesma absorção, emissões em instantes e destinos aleatórios |
| pauli_01_h_x_complexo | 06_pauli/estrutura_fina.py complexo | H: previsão de Bohr casa com o observado ✓; átomo de muitos elétrons (Ne): espectro denso, previsão vazia ✗ |
| pauli_02_lupa_halfa | estrutura_fina.py lupa | Faixa de Balmer + lupa na Hα: zoom contínuo, a linha vira dupla (perfil real) |
| pauli_03_dubleto | estrutura_fina.py dubleto | Emenda na 02: Bohr (1 seta, 1 pico) × observado (n = 2 em dois subníveis, 2 setas, 2 picos) |
| pauli_04_circ_elipse | 06_pauli/elipses.py circ_elipse | Emenda na p03: círculo n = 2 → elipse de mesmo a; elétron alterna e o subnível de cada órbita pulsa |
| pauli_05_relatividade | elipses.py relatividade | Círculo × elipse lado a lado, mesmo período; brilho ∝ v²; níveis descem 1 : 5 |
| pauli_06_duas_linhas | elipses.py duas_linhas | Emenda na p04: cada seta com sua órbita e seu pico |
| pauli_07_qual_elipse | elipses.py qual_elipse | Elipses fantasmas (k contínuo) → banda prevista ✗ → elipse "respira" |
| pauli_08_quantiza_k | elipses.py quantiza_k | Emenda na p07: semieixo menor trava em b = a·k/n; n = 1..3 com escada de semieixos |
| pauli_08_quantiza_k_rotulos | elipses.py quantiza_k_rotulos | A p08 com ℓ = 0…n − 1 e n = 1, 2, 3 (sem fórmula) |
| pauli_09_campos | campos.py campos | 3 fontes: placas → dupla (Stark Na D2), ímã → tripla (Cd), ímã → 6 (Na D2) |
| pauli_10_inclinacao_B (+ _rotulos) | campos.py inclinacao_B | Órbita n = k = 2 inclina em B; nível ∝ cos θ; só m = −2…2; 5 subníveis |
| pauli_11_tres_numeros | numeros.py tres_numeros | n (Bohr + Hα) → ℓ (formas, 3 subníveis) → m_ℓ (orientação em B); árvore de níveis 1 → 3 → 9 |
| pauli_12_estrutura_fina | validacao.py estrutura_fina | Grotrian n = 3/2 × ℓ: 3 saltos Δℓ = ±1 → componentes → dubleto da Hα ✓; Δℓ = 0 ✗ |
| pauli_13_zeeman | validacao.py zeeman | Cd ℓ = 2 → 1: B abre 5 e 3 subníveis; 9 saltos em 3 grupos Δm → tripla ✓ |
| pauli_14_halfa_menor | 06_pauli/anomalias.py halfa_menor | Emenda na p12: perfil da Hα medido mais estreito que o previsto (Lamb ×2,5) ✗ |
| pauli_15_zeeman_anomalo | anomalias.py zeeman_anomalo | H → átomo multieletrônico; Na D: previsto 3 + 3 × observado 4 + 6 ✗ |
| pauli_16_quatro_numeros | quatro_numeros.py quatro_numeros | Painéis n (tamanho), ℓ (forma), m_ℓ (orientação) × j (órbita igual, nível em dubleto) |
| pauli_00_h2_ionizada | 06_pauli/h2_ionizada.py | H₂⁺: dois H se aproximam, um elétron sai, o outro segue um oito estável em volta dos dois prótons |
| pauli_17_j_anomalias | anomalias.py j_anomalias | Emenda na p15: rótulos j, subníveis contados (4, 2, 2), previsão com j = observado ✓ |
| pauli_18_rotacao_oculta | quatro_numeros.py rotacao_oculta | Inserto: painel j + seta tracejada girando em volta do núcleo (hipótese vaga) + "?" dourado |
| pauli_19_aceitavel_inventado | quatro_numeros.py aceitavel_inventado | Emenda na p16: marcas douradas órbita → n, ℓ, m_ℓ ✓; j sem marca, rotação oculta em fantasma + "?" |
| pauli_20_camadas | 06_pauli/camadas.py camadas | Carbono: anéis coplanares (1913) → elipses → tetraedro 3D (1922) → cascas esféricas |
| pauli_21_camadas_niveis | camadas.py camadas_niveis | Emenda na p20: disco plano × camadas (câmera baixa); casca tracejada + órbitas fantasmas → níveis de energia |
| pauli_22_stoner | 06_pauli/stoner.py stoner | 2/3 do quadro: 3 cascas ↔ níveis; quadrados n×n × 2 lugares → 2, 8, 18; N = 2n² e n/N no vídeo |
| pauli_23_subniveis | stoner.py subniveis | Emenda na p22, quadro inteiro: He, Ne, Ar (2-8-8) → "L"s de ℓ → subníveis 1s…3d, ℓ = 0, 1, 2 no n = 3 → cascas viram regiões |
| pauli_24_valencia | 06_pauli/valencia.py | Quadro inteiro: um elétron por elemento (H…Ar) com a célula acendendo; He/Ne/Ar camada cheia + coluna 18; caroço × valência (Na); Li, Na, K → coluna 1 |
| pauli_25_restricao | 06_pauli/restricao.py | 2/3 à direita (Pauli à esquerda): Ne 3D tracejado + "?"; lugares nos níveis; sem limite, todos caem para n = 1 (20 s) ✗; estado real volta |
| pauli_26_dois_valores | 06_pauli/exclusao.py dois_valores | 2/3 à esquerda: 2s + 2p com trios (n, ℓ, m_ℓ), n² = 4 ✗; nível s em B se divide em 2; células viram 2 lugares (±½), 2n² = 8 ✓ |
| pauli_27_exclusao | exclusao.py exclusao | Emenda na p26: (n, ℓ, m_ℓ) → (n, ℓ, m_ℓ, m_s); cada elétron vira uma linha; 11º elétron repetiria (2, 1, 1, −½) ✗ → (3, 0, 0, +½) ✓ |
| pauli_28_reconstrucao | 06_pauli/reconstrucao.py | Layout da p25: Ne amontoado no n = 1 → lugares → excedentes sobem para o n = 2 → ✓ |
| spin_01_tres_numeros | 07_spin/tres_numeros.py | Bohr → elipses de Sommerfeld → painéis n (tamanho + níveis), ℓ (forma), m_ℓ (orientação), ✓ |
| spin_02_desconforto | 07_spin/desconforto.py | 2/3 à esquerda: tabela (n, ℓ, m_ℓ, m_s), 2º elétron igual ✗ → −½ ✓; "?"; neônio 2-8 + "?"; sem m_s as linhas coincidem |
