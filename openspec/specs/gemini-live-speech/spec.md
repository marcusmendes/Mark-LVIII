# gemini-live-speech Specification

## Purpose

Define o idioma de fala padrão da sessão Gemini Live e como IDs de voz válidos são lidos e persistidos sem depender de uma lista fixa de cinco nomes.

## Requirements

### Requirement: Idioma de fala padrão pt-BR na sessão Live

O sistema MUST configurar a sessão Live com código de idioma de fala **pt-BR** quando o usuário não tiver definido outro valor persistido.

#### Scenario: Primeira conexão sem configuração prévia

- **WHEN** não existe valor de idioma de fala salvo em configuração
- **THEN** a configuração de fala enviada ao Live API usa `language_code` **pt-BR**

#### Scenario: Idioma de fala personalizado persistido

- **WHEN** o usuário (ou migrador) definiu um `speech_language_code` válido BCP-47 em configuração
- **THEN** a sessão Live MUST usar esse código em `SpeechConfig.language_code`

### Requirement: Persistência de idioma de fala em configuração

O sistema SHALL armazenar o idioma de fala em `config/api_keys.json` via o gerenciador de configuração, sem escrita direta ao arquivo por outras partes do código.

#### Scenario: Leitura com default

- **WHEN** a chave de idioma de fala está ausente ou vazia
- **THEN** o leitor de configuração retorna **pt-BR**

#### Scenario: Gravação de valor válido

- **WHEN** é solicitada gravação de um código BCP-47 reconhecido (ex.: `en-US`, `pt-BR`)
- **THEN** o valor é persistido e subsequentemente retornado pelas funções de leitura

### Requirement: Persistência de voz sem whitelist fixa de cinco nomes

O sistema MUST aceitar e persistir IDs de voz salvos que sejam válidos para o Live API, não limitando-se à lista histórica de cinco prebuilt voices.

#### Scenario: Voz prebuilt histórica ainda válida

- **WHEN** `voice_name` salvo é um dos nomes prebuilt historicamente suportados (ex.: Charon, Kore)
- **THEN** `get_voice` retorna esse nome e a sessão pode conectá-lo como prebuilt

#### Scenario: ID de voz salvo fora da lista de cinco

- **WHEN** `voice_name` salvo é um identificador não vazio que passa na validação de formato do projeto (prebuilt conhecido ou padrão `voice_` + sufixo alfanumérico)
- **THEN** `get_voice` retorna o valor salvo sem rebaixar silenciosamente ao default

#### Scenario: Valor inválido ou vazio

- **WHEN** `voice_name` salvo está vazio ou falha na validação de formato
- **THEN** o sistema persiste ou resolve para o default de voz configurado e nunca envia string inválida ao Live API

### Requirement: Este change não altera a UI de seleção de voz

O sistema SHALL NOT, neste change, adicionar catálogo Voices API, lista curada substituta nem campo de texto livre para ID de voz na interface.

#### Scenario: Overlay de personalização inalterado quanto ao catálogo

- **WHEN** este change é aplicado isoladamente
- **THEN** a UI continua usando o mecanismo de seleção existente (cinco botões) até `dynamic-voice-catalog-ui` ser aplicado