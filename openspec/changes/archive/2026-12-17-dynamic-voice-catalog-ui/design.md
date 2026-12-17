# Design

## Context

- `gui/overlays.py` (`SettingsOverlay`) renderiza cinco `QPushButton` a partir de `AVAILABLE_VOICES`.
- `live-speech-language-pt-br` relaxa persistência e define `language_code` pt-BR — pré-requisito.
- `providers_panel.py` já lista vozes de alguns backends TTS; Live Voices API é contrato distinto.
- Motivação: `proposal.md`.

## Goals / Non-Goals

**Goals:**

- Módulo de fetch + cache (TTL ~15–60 min, invalidável ao abrir overlay).
- Preencher `QComboBox` ou lista scrollável estilizada com tema `gui/theme.py`.
- Sinal em `MainWindow` + método fino em `JarvisUI` (mesmo padrão `show_content`).

**Non-Goals:**

- Curar/subset de vozes no cliente.
- `QLineEdit` para ID custom.
- Tier 3 / `voice_…` fora do catálogo API (`live-voice-replication`).
- Alterar `SpeechConfig.language_code` (change 1).

## Decisions

1. **Módulo sugerido:** `core/live_voices.py` (ou `providers/gemini_live_voices.py`) usando `google.genai` / HTTP já usado no projeto; chave via `load_api_keys()`.
2. **Cache:** dict global `voices: list[VoiceEntry]` + `fetched_at` + lock; função `list_live_voices(force_refresh=False)`.
3. **Threading:** `threading.Thread(target=fetch, daemon=True)` → ao terminar, `player`/`JarvisUI` emite sinal com lista serializada (dicts JSON-safe).
4. **Overlay:** remover `voice_row` de botões; adicionar combo; seleção inicial = `get_voice()` se estiver na lista, senão primeira entrada ou placeholder “carregando…”.
5. **`AVAILABLE_VOICES`:** remover uso em overlays; opcional deprecate comment no config_manager até remoção total em apply.
6. **AGENTS.md:** subseção “Catálogo Live voices” com diagrama texto worker → `_voices_ready_sig` → slot.

**Alternativas:** QObject worker com moveToThread → mais Qt-idiomático mas mais código; Thread + signal preferido por consistência com plugins.

## Risks / Trade-offs

- **[Risco]** API lenta na primeira abertura → spinner + cache.
- **[Risco]** Centenas de vozes no combo → mitigar com busca futura (fora de escopo; registrar em Open Questions se necessário).
- **[Dependência]** Sem change 1, IDs salvos podem ser descartados → **bloqueador de apply**.

## Migration Plan

- Aplicar somente após `live-speech-language-pt-br`.
- Usuário com voz salva fora dos cinco: após change 1 já funciona; combo mostra entrada se API retornar.

## Open Questions

- Endpoint/SDK exato da Voices API na versão `google-genai` pinada em `requirements.txt` (confirmar na implementação contra documentação Google).
- Filtrar vozes por `language_code` pt-BR no cliente ou mostrar catálogo completo (produto: assumir catálogo completo salvo decisão contrária).