# Tasks

**Referências:** `live-speech-language-pt-br` (persistência, idioma); `dynamic-voice-catalog-ui` (catálogo e picker).

## Fase 1 — Planejamento (esta entrega OpenSpec)

- [x] 1.1 Revisar proposal/design/specs com stakeholders e confirmar que “somente prebuilt no runtime” até fase 2 é aceitável
- [x] 1.2 Registrar em issue ou nota interna o endpoint/campo SDK para `voice_…` a validar na fase 2

## Fase 2 — Implementação (futura; não executar neste pedido do usuário)

- [x] 2.1 Ramificar montagem de `VoiceConfig` em `main.py` para IDs `voice_…` versus prebuilt; verificar com teste unitário de montagem (mock types)
- [x] 2.2 Mapear erros de connect do Live API para mensagem de tier indisponível e fallback documentado; verificar cenário manual com conta sem tier 3
- [x] 2.3 Atualizar `readme.md` com requisito de tier 3 / voz replicada e link para picker dinâmico
- [x] 2.4 Confirmar que entradas `voice_…` no catálogo da change 2 disparam o ramo replicated após seleção

## Workflow follow-up

- Arquivar este change após fase 2 completa e specs verificadas em produção.