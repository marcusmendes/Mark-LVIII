# Proposal

## Why

O assistente usa o Gemini Live com áudio nativo, mas a sessão não declara um código de idioma de fala padrão e a persistência de voz ainda força cinco nomes fixos — o que impede guardar IDs válidos escolhidos pela API e prejudica o uso em português do Brasil como idioma principal. Este change prepara o runtime e a configuração antes do seletor dinâmico de vozes (change separado).

## What Changes

- Definir **pt-BR** como idioma de fala padrão da sessão Live (`SpeechConfig.language_code`).
- Expor leitura/gravação do idioma de fala em `memory/config_manager.py` (valor padrão `pt-BR`, migração suave para installs existentes).
- **Relaxar** a whitelist de voz em `get_voice` / `save_voice`: aceitar e persistir qualquer ID de voz já salvo que siga o formato suportado pelo Live (incluindo nomes prebuilt e IDs `voice_…`), sem campo de texto livre na UI e **sem** catálogo Voices API neste change.
- Atualizar `readme.md` (padrão pt-BR, comportamento de voz salva).
- Definir escopo de testes automatizados para config e montagem de `SpeechConfig` (sem testes de UI/Qt).

## Capabilities

### New Capabilities

- `gemini-live-speech`: Idioma de fala padrão da sessão Live e regras de persistência/validação de voz no config.

### Modified Capabilities

_(nenhuma — não há specs em `openspec/specs/` ainda)_

## Impact

- `memory/config_manager.py` — nova chave de config, semântica de `get_voice` / `save_voice`.
- `main.py` — `types.SpeechConfig` com `language_code`.
- `readme.md` — documentação do usuário.
- Testes em módulo de config ou testes existentes de providers (escopo definido em `tasks.md`).
- **Fora de escopo:** UI de catálogo de vozes, chamadas à Voices API, botões do overlay (`dynamic-voice-catalog-ui`).