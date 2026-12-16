# JOURNAL — animações Verve Científica
Entradas mais recentes no topo.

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
