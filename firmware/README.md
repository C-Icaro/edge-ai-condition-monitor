# Firmware

Status: `historical_v1_on_hold`

> Responsabilidades do monitor de condição V1. O firmware da V2 será definido somente após `CONCEPT-SELECTED`.

## Responsabilidades históricas

- boot e autoteste;
- aquisição do sensor com contadores de qualidade;
- extração de features versionadas;
- baseline e inferência TinyML;
- máquina de estados local;
- USB para captura e diagnóstico;
- Wi-Fi/MQTT sem bloquear inferência;
- versões e checksums no payload;
- configuração sem segredo rastreado.

## Stack candidata

PlatformIO com framework Arduino para ESP32-S3 é a hipótese inicial por reprodutibilidade e aderência ao histórico público. ESP-IDF permanece alternativa se medição de tempo, driver ou memória exigir.

A stack só será congelada depois de `FEASIBILITY-PASS`.

## Contrato de build

O primeiro commit de firmware deverá incluir:

- versão fixada da plataforma e bibliotecas;
- configuração de exemplo sem credenciais;
- build local e CI;
- testes de features com vetores de ouro;
- instruções de flash e captura;
- tabela de compatibilidade hardware/firmware/modelo.
