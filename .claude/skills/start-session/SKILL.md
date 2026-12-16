---
name: start-session
description: Abre uma sessão de trabalho no repo de animações Verve. Carrega o contexto (CLAUDE.md, guia de estilo, STATUS, journal, roteiros), confere ambiente e git, e propõe o plano da sessão. Use quando o Eudão digitar /start-session ou disser que vai começar a trabalhar.
---

# start-session

Objetivo: em menos de 1 minuto, deixar claro onde paramos e o que vamos fazer agora. **Não renderize nada nesta etapa.**

## 1. Carregar contexto (ler, não resumir em voz alta)
- `CLAUDE.md` e `docs/GUIA_DE_ESTILO.md` inteiros.
- `docs/STATUS.md` inteiro.
- As **3 últimas entradas** de `docs/JOURNAL.md`.
- `docs/ROTEIROS.md`: só os títulos (o que já foi entregue), para não repetir trabalho.

## 2. Conferir o ambiente
```bash
.venv/bin/python -c "import estilo, cairo, numpy; print('estilo ok')"
ffmpeg -version | head -1
```
Se falhar, diga o conserto exato (ex.: `source .venv/bin/activate && pip install -e .`, ou `brew install ffmpeg`) e pare até o Eudão resolver.

## 3. Conferir o git
```bash
git status --short
git log --oneline -5
git fetch -q origin && git rev-list --left-right --count main...origin/main
```
- Se houver alterações não commitadas, liste e pergunte se são de uma sessão anterior não encerrada. Sugira rodar `/end-session` antes.
- Se o remoto estiver à frente (segundo número > 0), avise e sugira `git pull`.

## 4. Abertura (máximo de 10 linhas, em pt-BR informal)
- **Onde paramos:** 1–2 linhas do STATUS e da última entrada do journal.
- **Pendências:** o que está em andamento ou nos próximos passos.
- **Estado:** ambiente ok/não; git limpo/sujo e sincronizado/não.
- **Pergunta final:** "Qual trecho do roteiro vamos animar hoje?"

Se o Eudão já colou o trecho do roteiro junto com o comando, pule a pergunta e vá direto para a proposta da animação (passo 1 do fluxo no CLAUDE.md).
