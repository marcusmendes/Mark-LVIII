# Design

## Context

- Hoje: `main.py` só usa `PrebuiltVoiceConfig(voice_name=…)`.
- `live-speech-language-pt-br`: persistência aceita `voice_…`; `language_code` pt-BR.
- `dynamic-voice-catalog-ui`: lista IDs da API; sem texto livre.
- Motivação: `proposal.md`.

## Goals / Non-Goals

**Goals (documentação técnica nesta fase):**

- Especificar ramificação na montagem de `LiveConnectConfig`.
- Definir fallbacks e mensagens quando tier 3 não está habilitado.
- Alinhar com tipos `google.genai.types` (campo exato a confirmar na implementação: p.ex. `voice` em `VoiceConfig` versus estrutura custom).

**Non-Goals (implementação imediata):**

- Upload/criação de nova voz replicada dentro do app.
- Bypass do picker com ID digitado.
- Alterar STT/TTS não-Live.

## Decisions

1. **Detecção:** `voice_id.startswith("voice_")` → ramo replicated; caso contrário → prebuilt (após validação change 1).
2. **Config API:** pseudocódigo:
   - prebuilt: `VoiceConfig(prebuilt_voice_config=PrebuiltVoiceConfig(voice_name=id))`
   - replicated: `VoiceConfig(voice=id)` ou estrutura documentada pelo Google para tier 3 — **confirmar no SDK durante fase de implementação** e registrar no código com link de doc.
3. **UX:** sem tela dedicada nesta fase; entradas `voice_…` surgem no mesmo combo do change 2. Se API não listar replicadas, feature fica inerte até API/conta suportar.
4. **Fallback:** em erro de connect atribuído a voz, log + oferta de voltar para `DEFAULT_VOICE` prebuilt (implementação fase 2).

**Alternativas:** segundo picker “minhas vozes” → rejeitado (um catálogo só).

## Risks / Trade-offs

- **[Risco]** Documentação Google / preview API muda campos → Mitigação: teste de integração manual com conta tier 3 na fase 2.
- **[Risco]** Usuário free seleciona `voice_…` listado por engano → Mitigação: mensagem de tier + revert.
- **[Dependência]** Picker dinâmico (change 2) para seleção; change 1 para persistência e idioma.

## Migration Plan

- Fase 1 (esta entrega): specs + design + tarefas.
- Fase 2: código em `main.py` + testes de montagem de config + README nota sobre tier 3.

## Open Questions

- Nome exato do campo protobuf/SDK para voz replicada na versão atual do `google-genai`.
- Se `language_code` pt-BR interage com vozes replicadas multilíngues.