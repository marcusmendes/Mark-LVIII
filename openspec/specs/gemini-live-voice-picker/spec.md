# gemini-live-voice-picker Specification

## Purpose

Exibir e selecionar vozes Gemini Live a partir do catálogo oficial da Voices API, sem lista curada embutida nem entrada de texto livre.

## Requirements

### Requirement: Catálogo obtido da Voices API

O sistema MUST obter a lista de vozes disponíveis para o projeto/conta via Voices API do provedor Live, não de uma lista hardcoded no código.

#### Scenario: Carregamento bem-sucedido

- **WHEN** a UI de personalização é aberta e há credencial válida para o provedor Live
- **THEN** o seletor de voz é preenchido com entradas retornadas pela API (identificador + rótulo exibível)

#### Scenario: Falha de rede ou API

- **WHEN** a chamada à Voices API falha ou expira
- **THEN** o usuário vê estado de erro ou lista vazia com mensagem clara, e a voz atual persistida permanece inalterada até uma seleção bem-sucedida

### Requirement: Sem lista curada e sem campo de texto livre

O sistema SHALL NOT oferecer lista fixa de cinco (ou qualquer) vozes como fonte primária de opções nem permitir digitar um ID de voz manualmente.

#### Scenario: Ausência de botões fixos

- **WHEN** o overlay de personalização é exibido após este change
- **THEN** não existem cinco botões nomeados Charon/Puck/Kore/Fenrir/Aoede como meio de seleção

#### Scenario: Seleção apenas do catálogo

- **WHEN** o usuário confirma uma nova voz
- **THEN** o ID salvo MUST ser um item presente na última lista obtida da API (ou a seleção atual se o catálogo ainda está carregando e o valor já era válido salvo)

### Requirement: Cache e atualização em thread de trabalho

O sistema MUST buscar o catálogo fora do thread principal Qt e entregar resultados ao thread da UI por mecanismo thread-safe.

#### Scenario: UI responsiva durante fetch

- **WHEN** o catálogo está sendo baixado
- **THEN** a janela principal permanece interativa e o seletor pode mostrar indicador de carregamento

#### Scenario: Reuso de cache

- **WHEN** uma segunda abertura do overlay ocorre dentro do TTL de cache configurado
- **THEN** o sistema MAY reutilizar o catálogo em memória sem nova chamada à API

### Requirement: Integração com persistência relaxada

O sistema MUST persistir a voz escolhida usando o mesmo fluxo de `save_voice` estabelecido em `live-speech-language-pt-br`.

#### Scenario: Seleção dispara reconexão Live

- **WHEN** o usuário salva uma voz diferente da sessão atual
- **THEN** o comportamento existente de troca de voz (reconnect sem manter contexto inadequado) é preservado

### Requirement: Documentação de threading para agentes

O repositório MUST documentar em `AGENTS.md` o padrão para fetch de catálogo (worker thread → sinal → slot Qt) como exemplo de integração UI.

#### Scenario: Contribuidor consulta regras

- **WHEN** um plugin ou action precisar preencher UI com dados de rede
- **THEN** `AGENTS.md` referencia este fluxo como modelo, sem criar widgets em worker threads