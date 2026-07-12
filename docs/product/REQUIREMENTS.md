# Requirements

Status: `historical_v1_on_hold`

> Requisitos do monitor de condição V1. Preservados para auditoria, mas não executáveis. Um conjunto novo será criado após `CONCEPT-SELECTED`.

As metas abaixo eram provisórias e não se aplicam à discovery V2.

## Requisitos funcionais

| requirement_id | requisito | prioridade | teste |
| --- | --- | --- | --- |
| `REQ-SYS-001` | adquirir aceleração triaxial em janelas com timestamp e contador de perda | must | `TEST-ACQ-001` |
| `REQ-SYS-002` | calcular RMS, pico, crest factor, kurtosis e energia espectral versionados | must | `TEST-FEAT-001` |
| `REQ-SYS-003` | executar baseline determinístico antes de habilitar TinyML | must | `TEST-ML-001` |
| `REQ-SYS-004` | executar modelo local e emitir escore, limiar e versão | must | `TEST-ML-002` |
| `REQ-SYS-005` | indicar estado local sem depender de rede | must | `TEST-UI-001` |
| `REQ-SYS-006` | publicar telemetria e alerta por MQTT com schema versionado | must | `TEST-IOT-001` |
| `REQ-SYS-007` | continuar inferência e registrar degradação quando Wi-Fi/MQTT falhar | must | `TEST-OFFLINE-001` |
| `REQ-SYS-008` | expor versão de hardware, firmware, features e modelo | must | `TEST-VERSION-001` |
| `REQ-SYS-009` | permitir captura de dataset por USB sem credenciais | must | `TEST-DATA-001` |
| `REQ-SYS-010` | aceitar configuração de rede sem segredo commitado | should | `TEST-SEC-001` |
| `REQ-SYS-011` | suportar sensor externo de temperatura ou corrente por expansão | could | `TEST-EXP-001` |

## Requisitos de hardware

| requirement_id | requisito | prioridade | teste |
| --- | --- | --- | --- |
| `REQ-HW-001` | usar módulo ESP32-S3 adequado ao orçamento de memória medido | must | `TEST-BRINGUP-001` |
| `REQ-HW-002` | integrar sensor de vibração triaxial por barramento adequado à taxa alvo | must | `TEST-BRINGUP-002` |
| `REQ-HW-003` | receber alimentação de 5 V por USB-C e operar internamente em tensão segura | must | `TEST-POWER-001` |
| `REQ-HW-004` | incluir proteção, desacoplamento e sequência de boot conforme datasheets | must | `TEST-POWER-002` |
| `REQ-HW-005` | expor pontos de teste de alimentação, reset, boot e barramento do sensor | must | `TEST-DFT-001` |
| `REQ-HW-006` | incluir LED de estado e botão configurável | should | `TEST-UI-001` |
| `REQ-HW-007` | reservar keepout de antena e método de fixação rígida | must | `TEST-RF-MECH-001` |
| `REQ-HW-008` | evitar medição direta de rede elétrica | must | `TEST-SAFETY-001` |
| `REQ-HW-009` | usar PCB FR-4 de duas camadas salvo justificativa registrada | should | `TEST-MFG-001` |

## Requisitos de dados e ML

| requirement_id | requisito | prioridade | teste |
| --- | --- | --- | --- |
| `REQ-ML-001` | registrar metadados de sessão, montagem, condição, velocidade, carga e versões | must | `TEST-DATA-002` |
| `REQ-ML-002` | dividir treino/validação/teste por sessão física antes do janelamento | must | `TEST-SPLIT-001` |
| `REQ-ML-003` | manter holdout sem uso em tuning | must | `TEST-SPLIT-002` |
| `REQ-ML-004` | comparar TinyML com ao menos um baseline simples | must | `TEST-ML-003` |
| `REQ-ML-005` | medir falso alerta, latência, memória e métrica de decisão | must | `TEST-ML-004` |
| `REQ-ML-006` | versionar modelo, features, limiar e dados de origem | must | `TEST-VERSION-002` |
| `REQ-ML-007` | não inferir diagnóstico causal a partir de escore de anomalia | must | `TEST-CLAIM-001` |

## Requisitos não funcionais

| requirement_id | meta inicial | prioridade | teste |
| --- | --- | --- | --- |
| `REQ-NFR-001` | boot e indicação local em até 10 s | should | `TEST-PERF-001` |
| `REQ-NFR-002` | latência p95 de inferência até 250 ms após fechar a janela | should | `TEST-PERF-002` |
| `REQ-NFR-003` | falso alerta abaixo de 5% em sessão nominal estável de 30 min | should | `TEST-ML-004` |
| `REQ-NFR-004` | F1 macro de pelo menos 0,85 para estados controlados, se houver classificador | should | `TEST-ML-005` |
| `REQ-NFR-005` | zero segredo nos arquivos rastreados | must | `TEST-SEC-002` |
| `REQ-NFR-006` | build e validação reproduzíveis em ambiente limpo | must | `TEST-REPRO-001` |
| `REQ-NFR-007` | documentação distingue meta, simulação e resultado | must | `TEST-CLAIM-002` |

## Requisitos de fabricação

| requirement_id | requisito | prioridade | teste |
| --- | --- | --- | --- |
| `REQ-MFG-001` | cada componente montado tem código LCSC, estoque e data auditados | must | `TEST-BOM-001` |
| `REQ-MFG-002` | pacote contém fonte EDA, Gerber, BOM e CPL coerentes | must | `TEST-PACKAGE-001` |
| `REQ-MFG-003` | ERC, DRC e DFM sem erro não justificado | must | `TEST-EDA-001` |
| `REQ-MFG-004` | polaridade, rotação, lado e designators revisados | must | `TEST-CPL-001` |
| `REQ-MFG-005` | pacote final recebe revisão, versão e SHA-256 | must | `TEST-PACKAGE-002` |

## Requisitos da parceria

Os requisitos `REQ-PAR-001` a `REQ-PAR-010` estão em `docs/partnership/COLLABORATION_BRIEF.md` e são condicionais a `PARTNER-CONFIRMED`.

## Critérios de aceite do MVP

O MVP é aceito somente se:

1. hardware, firmware e sensor passam no bring-up;
2. aquisição e features são reproduzíveis em sessões independentes;
3. baseline e TinyML são avaliados sem vazamento;
4. alerta local continua em perda de rede;
5. dashboard mostra estado, escore, limiar e versões;
6. pacote técnico permite reprodução;
7. relatório publica métricas e limites, inclusive resultado abaixo da meta;
8. conteúdo cumpre divulgação e revisão sem distorcer evidência.
