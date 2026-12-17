# Design

## Context

- `main.py` monta `types.SpeechConfig` só com `PrebuiltVoiceConfig(voice_name=get_voice())`, sem `language_code`.
- `memory/config_manager.py` define `AVAILABLE_VOICES` (cinco nomes) e descarta qualquer outro valor em `get_voice` / `save_voice`.
- Não há specs baseline em `openspec/specs/`; este change cria a primeira capability `gemini-live-speech`.
- Motivação: ver `proposal.md`.

## Goals / Non-Goals

**Goals:**

- Centralizar default **pt-BR** para fala Live e permitir override persistido.
- Validar formato de ID de voz sem restringir à lista de cinco, preparando IDs da Voices API e futuros `voice_…`.
- Manter alterações mínimas e testáveis sem Qt.

**Non-Goals:**

- Buscar ou exibir catálogo de vozes (change `dynamic-voice-catalog-ui`).
- Suportar digitação livre de voz na UI.
- Implementar ramificação `voice_…` / tier 3 (`live-voice-replication`).
- Alterar STT/TTS locais (Piper, ElevenLabs, system).

## Decisions

1. **Chave de config:** `speech_language_code` em `api_keys.json`, lida via `get_speech_language_code()` / `save_speech_language_code()` (ou nomes alinhados ao estilo do módulo). Default **`pt-BR`**.
2. **`SpeechConfig`:** adicionar `language_code=get_speech_language_code()` ao construir `types.SpeechConfig` em `main.py`.
3. **Validação de voz:** substituir membership em `AVAILABLE_VOICES` por validador explícito, por exemplo:
   - aceitar nomes na lista legada **ou**
   - strings que casam com regex de prebuilt (`^[A-Za-z][A-Za-z0-9_]*$` com tamanho razoável) **ou**
   - IDs `voice_[A-Za-z0-9_-]+` para forward-compat com replicação.
   - Rejeitar vazio, espaços, ou caracteres de controle → fallback `DEFAULT_VOICE`.
4. **`AVAILABLE_VOICES`:** manter constante apenas onde a UI ainda precisa até change 2; não usar como gate de persistência após este change.
5. **Testes:** funções puras em `config_manager` + smoke opcional que inspeciona dict/kwargs de config Live sem abrir socket (mock de `get_voice` / language).

**Alternativas consideradas:** inferir idioma só do modelo → rejeitado (requisito explícito pt-BR); manter whitelist → rejeitado (bloqueia catálogo dinâmico).

## Risks / Trade-offs

- **[Risco]** API rejeitar `language_code` em modelos antigos → Mitigação: documentar em readme; se falha de connect, log + issue para fallback por modelo (fora deste change se não ocorrer em testes).
- **[Risco]** Regex permissiva aceitar lixo → Mitigação: validação estrita de formato, não de existência na API; existência validada no picker (change 2).
- **[Trade-off]** Installs com voz salva inválida antiga voltam ao default → aceitável; uma vez só.

## Migration Plan

- Deploy: release com leitura que injeta default pt-BR sem reescrever JSON na primeira leitura (lazy default).
- Rollback: reverter commit; chave nova ignorada por versões antigas.

## Open Questions

- Nomes de função públicas exatos no `config_manager` (seguir padrão `get_*` existente na implementação).