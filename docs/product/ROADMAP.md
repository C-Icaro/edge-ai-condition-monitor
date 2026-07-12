# Roadmap

Status: `historical_v1_on_hold`

> Roadmap do candidato V1. Um roadmap novo será criado somente depois de `CONCEPT-SELECTED`.

## Fase 0 - Parceria e viabilidade

Saída:

- termos escritos;
- escolha de EDA;
- prova com dev kit;
- sensor e BOM candidatos auditados;
- protocolo preliminar.

Gate: `PARTNER-CONFIRMED` + `FEASIBILITY-PASS`.

## Fase 1 - Revisão A de hardware

Saída:

- esquemático revisado;
- PCB de duas camadas;
- gabinete/fixture preliminar;
- ERC, DRC e DFM;
- Gerber, BOM, CPL e hash.

Gate: `FABRICATION-READY`.

## Fase 2 - Fabricação

Saída:

- pedido aprovado;
- registro de configuração sem publicar dados privados;
- assets de conteúdo do processo;
- inspeção no recebimento.

Gate: `BRINGUP-PASS`.

## Fase 3 - Firmware e dados

Saída:

- aquisição e features;
- telemetria versionada;
- fixture final;
- protocolo congelado;
- dataset por sessões.

Gate: `DATASET-FROZEN`.

## Fase 4 - Edge AI e produto

Saída:

- baseline;
- modelo TinyML;
- avaliação holdout;
- dashboard;
- resultados e limitações.

Gate: `MODEL-VALIDATED` ou decisão `conditional/iterate/stop`.

## Fase 5 - Conteúdo e release

Saída:

- release técnico;
- guia de reprodução;
- artigo;
- vídeo principal e curto;
- disclosure preenchido;
- revisão e publicação.

Gate: `PUBLISHED`.

## Backlog de revisão B

- temperatura de contato;
- corrente em placa filha de baixa tensão;
- armazenamento local;
- provisionamento BLE;
- atualização OTA assinada;
- comparação entre dispositivos;
- Home Assistant ou integração industrial experimental;
- estudo de domínio cruzado com outro motor.

Nenhum item da revisão B pode bloquear o MVP.
