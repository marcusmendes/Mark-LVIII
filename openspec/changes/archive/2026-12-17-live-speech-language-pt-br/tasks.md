# Tasks

## 1. Configuração de idioma de fala

- [x] 1.1 Adicionar `get_speech_language_code` / `save_speech_language_code` em `memory/config_manager.py` com default **pt-BR** e verificar via teste unitário que ausência de chave retorna `pt-BR`
- [x] 1.2 Garantir que códigos inválidos não são persistidos (fallback pt-BR ou rejeição documentada) e cobrir com teste

## 2. Relaxamento de persistência de voz

- [x] 2.1 Implementar validador de formato de `voice_name` e atualizar `get_voice` / `save_voice` para não depender só de `AVAILABLE_VOICES`; verificar com testes: prebuilt legado, ID `voice_…` fictício válido, string inválida → default
- [x] 2.2 Documentar no código que existência na API não é verificada aqui (picker na change 2)

## 3. Sessão Live

- [x] 3.1 Passar `language_code` em `types.SpeechConfig` em `main.py` usando o getter de config; verificar com teste que monta estrutura/config (mock) contendo `pt-BR` por default

## 4. Documentação

- [x] 4.1 Atualizar `readme.md`: idioma de fala padrão pt-BR, voz salva pode ser qualquer ID válido (sem UI de catálogo até change 2); revisar manualmente o trecho de Voice Picker para não prometer só cinco nomes de forma absoluta

## 5. Escopo de testes (sem UI)

- [x] 5.1 Adicionar ou estender testes em `providers/_tests.py` ou novo módulo de teste de config conforme convenção do repo; executar o comando de teste usado no projeto e confirmar verde

## Workflow follow-up

- Aplicar `dynamic-voice-catalog-ui` após este change estar arquivado ou mergeado.