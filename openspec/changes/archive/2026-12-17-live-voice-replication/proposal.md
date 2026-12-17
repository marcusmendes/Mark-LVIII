# Proposal

## Why

Além de vozes prebuilt, o ecossistema Gemini Live suporta vozes customizadas/replicadas identificadas por IDs `voice_…` (tier de produto superior). O projeto hoje só envia `PrebuiltVoiceConfig.voice_name`. Este change planeja como selecionar e conectar esse modo sem misturar com o catálogo prebuilt da change `dynamic-voice-catalog-ui`.

## What Changes

- Especificar comportamento desejado quando `voice_name` (ou config equivalente) for um ID `voice_…`: usar `VoiceConfig` com campo de voz customizada/replicada conforme contrato da API (tier 3 / capacidade premium).
- Delinear UX mínima (provavelmente reutilizando persistência e picker apenas se a API listar tais vozes; caso contrário fluxo separado) — **implementação de código fica para fase posterior**; nesta entrega o foco é proposal + design + specs + tarefas explícitas “fase 2”.
- Referenciar `dynamic-voice-catalog-ui` para listagem e `live-speech-language-pt-br` para `language_code` e persistência.

## Capabilities

### New Capabilities

- `gemini-live-voice-replication`: Uso de IDs `voice_…` na sessão Live e regras de elegibilidade/tier.

### Modified Capabilities

_(nenhuma)_

## Impact

- `main.py` — ramificação em `_build_live_config` / `SpeechConfig` (futuro).
- `memory/config_manager.py` — possível distinção prebuilt vs replicated (futuro).
- Documentação e limites de produto (tier 3, quotas, falha graciosa).
- **Não inclui** nesta fase: código de produção; apenas planejamento validável.