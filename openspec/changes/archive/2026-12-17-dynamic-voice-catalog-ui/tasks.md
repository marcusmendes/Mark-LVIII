# Tasks

**Pré-requisito:** change `live-speech-language-pt-br` aplicado (persistência + `language_code`).

## 1. Catálogo Voices API

- [x] 1.1 Implementar `core/live_voices.py` (nome final conforme design) com fetch, parse de id/nome, cache TTL e testes unitários com resposta HTTP mockada
- [x] 1.2 Tratar falha (timeout, 401, corpo inválido) retornando erro estruturado sem raise para a UI

## 2. Threading e JarvisUI

- [x] 2.1 Adicionar sinal/slot em `gui/window.py` e método público em `ui.py` para entregar lista de vozes ao overlay; verificar que nenhum widget é criado fora do thread Qt
- [x] 2.2 Disparar fetch em `threading.Thread` ao abrir overlay; verificar manualmente que a UI não congela

## 3. Overlay

- [x] 3.1 Remover os cinco botões e `_voice_btns` em `gui/overlays.py`; adicionar seletor Qt populado pelo catálogo; verificar que não há `QLineEdit` para voz
- [x] 3.2 Manter fluxo `saved` / `save_voice` / `on_voice_change` existente em `gui/window.py`

## 4. AGENTS.md

- [x] 4.1 Documentar padrão worker → signal → Qt para catálogo Live; revisar que texto está alinhado com `AGENTS.md` threading rules

## 5. Verificação

- [x] 5.1 Testes automatizados do módulo de catálogo + smoke manual: abrir overlay, aguardar lista, trocar voz, confirmar reconnect Live

## Workflow follow-up

- Implementar `live-voice-replication` separadamente após picker estável.