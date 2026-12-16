# Animações — Verve Científica

Animações científicas (Python + cairo + ffmpeg) para os vídeos do canal. Estilo único definido em `docs/GUIA_DE_ESTILO.md` e implementado no pacote `estilo/`.

## Instalação (macOS)
```bash
brew install cairo pkg-config ffmpeg
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
python ferramentas/teste_estilo.py
```

## Uso
```bash
source .venv/bin/activate
python cenas/03_compton/compton.py angulos renders/03_compton/compton_3_angulo.mp4
python cenas/03_compton/compton.py angulos previews/ang --frames 5,15   # prévia
python ferramentas/folha.py "previews/ang_*.png"                       # folha de contato
```
Ver `CLAUDE.md` para o fluxo de trabalho com o Claude Code.
