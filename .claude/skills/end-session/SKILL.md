---
name: end-session
description: Encerra a sessão no repo de animações Verve. Registra os roteiros das animações entregues, atualiza STATUS e JOURNAL, confere o guia de estilo, limpa as prévias e faz commit + push com o OK do Eudão. Use quando o Eudão digitar /end-session ou disser que vai parar por hoje.
---

# end-session

Objetivo: a próxima sessão (ou outra máquina, ou o Claude na nuvem) deve conseguir retomar só lendo `docs/STATUS.md` e `docs/JOURNAL.md`.

## 1. Inventário da sessão
```bash
git status --short
git diff --stat
ls -lt renders/*/ 2>/dev/null | head -20
```
Monte a lista: cenas novas ou alteradas, animações renderizadas nesta sessão, mudanças em `estilo/`.

## 2. Roteiros (`docs/ROTEIROS.md`)
Para cada animação **entregue nesta sessão** que ainda não esteja registrada, acrescente na seção do tema:
- arquivo MP4, script e modo, e o comando exato de render;
- duração e tabela de tempos (o que acontece e quando);
- coordenadas-âncora (px) para os rótulos da edição;
- ressalvas de rigor (o que foi exagerado e por quê).

## 3. Guia de estilo
Se `estilo/base.py` ganhou um elemento ou parâmetro novo, confira se está documentado em `docs/GUIA_DE_ESTILO.md` (seção 4, Vocabulário visual). Se não estiver, documente.

## 4. STATUS (`docs/STATUS.md`)
Reescreva as seções para refletirem o estado **atual**, em itens curtos:
- **Entregue:** lista cumulativa por tema.
- **Em andamento:** o que ficou pela metade e em que ponto exato.
- **Próximos passos:** o que o Eudão indicou como próximo.
- **Decisões em aberto:** perguntas que dependem dele.

## 5. JOURNAL (`docs/JOURNAL.md`)
Acrescente **no topo** uma entrada:
```
## AAAA-MM-DD — <título curto>
- Feito: ...
- Decisões (e por quê): ...
- Problemas e soluções: ...
- Próximo: ...
```
Seja factual e breve. Registre também as preferências que o Eudão expressou sobre o visual (ex.: "não quer caixas destacando figuras"). Se a preferência valer para sempre, leve-a também ao guia de estilo.

## 6. Limpeza
- Liste e apague `previews/*.png`, que são temporários e estão fora do git.
- **Nunca apague nada em `renders/`.**

## 7. Commit e push
- Mostre `git diff --stat` e proponha a mensagem: `sessão AAAA-MM-DD: <resumo>`.
- **Espere o OK do Eudão** e então rode:
```bash
git add -A && git commit -m "<mensagem>" && git push
```
- Confirme que deu certo (`git log --oneline -1` e `git status` limpo).

## 8. Fechamento (máximo de 5 linhas)
O que saiu hoje, onde estão os MP4, o próximo passo sugerido.
