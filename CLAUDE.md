# CLAUDE.md — Animações Verve Científica

## O projeto
Animações científicas para os vídeos do canal **Verve Científica** (divulgação de física), série de teoria quântica: Einstein e os quanta de luz, efeito fotoelétrico, efeito Compton, e o que vier depois.
O autor é o Eudão (Prof. Eudes Fileti, físico). Ele escreve o roteiro em texto, pede a animação de um trecho e insere textos, equações e legendas depois, na edição do vídeo.

## Regras inegociáveis
1. **Siga `docs/GUIA_DE_ESTILO.md`** em toda animação: paleta, medidas, vocabulário visual e movimento. Consistência visual entre as animações é o requisito número 1.
2. **Nenhum texto, número, equação ou rótulo dentro do vídeo**, salvo quando o Eudão pedir (ex.: o bloco do Bohr quantitativo, com equações no vídeo). Nesse caso, use sempre `estilo.tipo` (ver o guia, seção 4). Ticks e cotas sem legenda são permitidos.
3. **Fundo branco.** Transparência só quando o Eudão pedir explicitamente: aí o render vai para `.mov` (ProRes 4444 com alfa, ~6 MB/s, pesado: a p11 de 52 s deu ~320 MB). Vale quando há traço muito fino/claro que sumiria no branco sobre o fundo do vídeo no Premiere. Numa cena com alfa, não pinte branco para esconder algo (use recorte ou `OPERATOR_CLEAR`).
4. **Rigor físico.** Cinemática e escalas calculadas de verdade. Se algo for exagerado para ficar visível, diga explicitamente o quê e por quê.
5. **Use o pacote `estilo`** (`from estilo import *`) para todos os elementos: elétron, íon, pacote de fóton, flash, rastro, placa, recipiente, feixe, setas e `render()`. Não redesenhe esses elementos à mão. Se faltar um elemento recorrente, adicione-o em `estilo/base.py` e documente no guia.
6. Não altere scripts de animações já entregues sem pedido. **Correção pedida pelo Eudão: o MP4 corrigido sobrescreve o original, com o mesmo nome** (nada de `_rotulos`, `_v2`, `_novo` ao lado do antigo; no script, corrija o modo existente). Arquivo ou modo novo só para uma variação que ele queira manter junto com a original.

## Sessões
- **Abrir:** `/start-session` carrega o contexto (STATUS, journal, git, ambiente) e propõe o plano.
- **Fechar:** `/end-session` registra os roteiros, atualiza STATUS e JOURNAL, limpa as prévias e faz commit + push (com OK do Eudão).
- `docs/STATUS.md` é a foto atual do projeto e `docs/JOURNAL.md` é o diário cronológico. Ambos são a memória entre sessões: mantenha-os curtos e verdadeiros.
- Hooks sonoros (`.claude/settings.json`): o som Glass toca quando você termina e o Ping quando está esperando o Eudão. Antes de uma pergunta ou permissão importante, deixe a pergunta clara na última linha.
- **Economia de contexto:** o Claude não vê o contador de tokens, então usa sinais. Ao fim da entrega em que qualquer um deles ocorrer, ponha na primeira linha: "⚠️ Contexto longo: sugiro `/end-session` e reiniciar." Os sinais são:
  - 3 animações entregues na sessão (contando refações);
  - ~15 imagens de prévia lidas;
  - a conversa já passou por uma compactação automática.
  O Eudão confere com `/context`.
- **Prévias baratas:** folhas com `-w 480` (¼ dos pixels da padrão) e no máximo 4 quadros. Recorte em resolução cheia só para conferir detalhe fino.

## Estrutura
```
estilo/            pacote com o vocabulário visual e o render (pip install -e .)
cenas/NN_tema/     um script por animação ou família de animações
docs/              GUIA_DE_ESTILO.md, ROTEIROS.md (tempos/âncoras), STATUS.md (foto atual), JOURNAL.md (diário)
ferramentas/       folha.py (folha de contato das prévias), teste_estilo.py
referencias/       imagens de inspiração enviadas pelo Eudão
previews/          PNGs de teste (fora do git)
renders/NN_tema/   MP4 finais (fora do git)
```

## Fluxo de trabalho para cada animação nova
1. Ler o trecho do roteiro e **decompô-lo em informações** (cada ideia física ou afirmação). Cada informação vira uma ou mais animações, didáticas e visuais o bastante para se sustentar sem a narração. Propor em poucas linhas, numa tabela informação → animação: layout e fases de cada uma. Se uma animação cobrir mais de uma informação, dizer por quê.
2. Escrever a cena em `cenas/NN_tema/<nome>.py` a partir de `cenas/_modelo.py`.
3. **Prévia antes do render:** gerar 2–4 quadros nos momentos mais cheios (`--frames t1,t2,...`) em `previews/`, montar a folha com `python ferramentas/folha.py previews/<prefixo>*.png` e **olhar a imagem** (ler o PNG). Corrigir o que estiver feio: sobreposição, corte nas bordas, elemento ilegível.
4. Fazer o render completo **uma vez** para `renders/NN_tema/<nome>.mp4` (ou `.mov` se o alfa foi pedido).
5. Entregar:
   - o caminho do MP4;
   - um **roteiro de tempos** (tabela de quando acontece o quê);
   - **textos sugeridos à parte** (rótulos, equações, legendas que a cena pede), cada um com sua **coordenada-âncora** em px e o intervalo de tempo, para o Eudão inserir na edição;
   - as ressalvas de rigor.

   Registrar o roteiro em `docs/ROTEIROS.md`.
6. Quando o Eudão aprovar, fazer o commit: `git add -A && git commit -m "<tema>: <animação>"`.

## Técnica
- Quadro de 1920×1080 a 30 fps. `estilo.render()` escolhe pela extensão: `.mp4` = H.264 CRF 16, veryfast, yuv420p, fundo branco (padrão); `.mov` = ProRes 4444 com alfa, só sob pedido (o Eudão edita no Premiere, que importa ProRes 4444 com alfa nativo; qscale 11 e alfa de 8 bits). Prévias (`--frames`) saem em PNG branco.
- Rodar sempre pela raiz do repo com o Python do venv (o shell do Claude Code não ativa o venv): `.venv/bin/python cenas/03_compton/compton.py angulos renders/03_compton/x.mp4`. Nunca use `python`/`python3` puro.
- Os renders levam de 1 a 3 minutos no laptop. Rode em primeiro plano, sem tmux e sem fila.

## Comunicação
- Português brasileiro, tom informal e direto, sem enchimento. Pode chamar de "Eudão".
- Diga claramente quando uma ideia dele tiver um problema (físico ou visual) e proponha a alternativa.
- **Roteiro já gravado: não sugira correções no texto.** Só em erro grosseiro ou muito sério, sugira um comentário na tela, no slide correspondente do vídeo (pedido de 2026-12-25). As cenas seguem o áudio sem contradizê-lo.
- Para mudanças pequenas, faça edições cirúrgicas. Não reescreva arquivos inteiros sem necessidade.
