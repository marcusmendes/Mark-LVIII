# Proposal

## Why

A UI fixa cinco botões (`AVAILABLE_VOICES`) enquanto a Voices API do Gemini oferece um catálogo maior e em evolução. O usuário decidiu listar vozes dinamicamente na interface, sem lista curada embutida e sem digitação livre de ID — apenas escolha a partir do catálogo obtido da API.

## What Changes

- Worker em thread de fundo para buscar vozes na **Voices API**, com cache em memória e TTL razoável.
- Substituir a fileira de **cinco botões** no overlay de personalização (`gui/overlays.py`) por um **seletor Qt** (combo/lista) populado pelo catálogo.
- Sinal thread-safe / padrão `JarvisUI` para entregar resultados ao thread Qt (documentar em `AGENTS.md`).
- Remover dependência da UI em `AVAILABLE_VOICES` como fonte de opções (a lista hardcoded deixa de alimentar o picker; persistência relaxada vem de `live-speech-language-pt-br`).
- **Não incluir:** lista curada estática, campo de texto para ID manual, replicação de voz (`live-voice-replication`).

## Capabilities

### New Capabilities

- `gemini-live-voice-picker`: Catálogo dinâmico de vozes Live na UI e fluxo de seleção/persistência via API.

### Modified Capabilities

_(nenhuma)_

## Impact

- Novo módulo auxiliar (ex.: `core/` ou `providers/`) para fetch/cache da Voices API.
- `gui/overlays.py`, possivelmente `gui/window.py` / `ui.py` para sinais.
- `AGENTS.md` — padrão de threading para fetch assíncrono → Qt.
- **Dependência:** aplicar `live-speech-language-pt-br` antes (persistência e `language_code` pt-BR).