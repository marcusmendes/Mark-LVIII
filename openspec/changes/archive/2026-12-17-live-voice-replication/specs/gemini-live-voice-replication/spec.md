# Spec Delta

## Purpose

Permitir que a sessão Live use vozes replicadas/customizadas identificadas por IDs `voice_…` quando o projeto e a conta tiverem tier/capacidade adequados (tier 3).

## ADDED Requirements

### Requirement: Distinção prebuilt versus voz replicada

O sistema MUST montar `VoiceConfig` de forma diferente quando o ID persistido for voz prebuilt (nome curto) versus ID replicado com prefixo `voice_`.

#### Scenario: Voz prebuilt selecionada

- **WHEN** `get_voice()` retorna um nome prebuilt suportado por `PrebuiltVoiceConfig`
- **THEN** a sessão Live MUST usar `prebuilt_voice_config` com esse nome

#### Scenario: ID replicado selecionado

- **WHEN** `get_voice()` retorna um ID que começa com `voice_` e passa na validação de formato
- **THEN** a sessão Live MUST configurar o campo de voz customizada/replicada exigido pela API (não somente `prebuilt_voice_config`)

### Requirement: Elegibilidade de tier

O sistema SHALL detectar ou assumir documentadamente quando a conta não tem direito a voz replicada e MUST falhar de forma graciosa.

#### Scenario: Connect rejeitado por tier

- **WHEN** o Live API recusa a sessão por voz replicada indisponível
- **THEN** o usuário recebe mensagem compreensível no log/UI e a configuração anterior ou voz prebuilt default pode ser restaurada conforme política documentada em design

### Requirement: Catálogo e seleção delegados ao picker dinâmico

Quando a Voices API listar entradas `voice_…`, o seletor definido em `gemini-live-voice-picker` MUST ser o único meio de escolha na UI (sem texto livre).

#### Scenario: Entrada replicada no catálogo

- **WHEN** o catálogo dinâmico inclui um ID `voice_…`
- **THEN** o usuário pode selecioná-lo e persistir via `save_voice` como qualquer outra entrada

### Requirement: Fase de implementação

Neste change, os requisitos acima MUST definir o comportamento alvo documentado; o código de produção SHALL ser entregue apenas na fase 2 marcada em `tasks.md`, salvo decisão explícita de antecipar implementação.

#### Scenario: Apenas planejamento mergeado

- **WHEN** apenas artifacts OpenSpec deste change estão no repositório
- **THEN** o runtime ainda pode usar somente prebuilt até a fase de implementação ser executada