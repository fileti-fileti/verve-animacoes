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

## Em andamento
- Nada pela metade.

## Próximos passos
- Próximo trecho do roteiro de Bohr (provavelmente as linhas espectrais e Balmer, a confirmar com o Eudão).

## Decisões em aberto
- `caixa_fotons.mp4` não está neste repo: regenerar em `renders/01_einstein/` se for usada no trecho do 3º postulado.
- Texto do roteiro: Bohr (1913) partiu de Planck, não dos quanta de luz de Einstein (sugerida outra redação); "mudar em múltiplos de h/2π" → "assumir valores múltiplos".
- Rótulos dentro do vídeo: foi uma exceção só para o gráfico da 6. Vira padrão para gráficos? Se sim, `rotulo` vai para o `estilo`.
- Neste terminal o PATH não tinha `/opt/homebrew/bin` (o ffmpeg sumia). Conferir o ambiente do shell do Claude Code.
- Compton com λ real (Mo Kα); variantes com fundo transparente.
