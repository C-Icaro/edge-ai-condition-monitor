# Concept Selection

Status: `historical_v1_reopened`

Decisão original: `DEC-20260712-001`
Decisão de reabertura: `DEC-20260712-007`

> Esta matriz é preservada para auditoria. Ela não representa a seleção atual porque subponderou vontade autoral, movimento e impacto visual. A exploração vigente está em `docs/product/CONCEPT_EXPLORATION_V2.md`.

## Critérios

Notas de 1 a 5. O total ponderado é um instrumento de decisão interno, não evidência de mercado.

| critério | peso |
| --- | ---: |
| aderência ao perfil público | 20 |
| visibilidade dos serviços JLCPCB | 20 |
| viabilidade no prazo | 20 |
| testabilidade | 15 |
| apelo de conteúdo | 10 |
| diferenciação de portfólio | 10 |
| reutilização aberta | 5 |
| **total** | **100** |

## Matriz

| conceito | perfil | JLCPCB | prazo | teste | conteúdo | diferença | reuso | total / 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| monitor de condição vibration-first | 5 | 5 | 4 | 5 | 5 | 5 | 5 | **96** |
| monitor ambiental AIoT | 5 | 3 | 5 | 4 | 4 | 2 | 5 | 81 |
| módulo robótico multifuncional | 5 | 5 | 3 | 4 | 5 | 4 | 4 | 86 |
| inspeção visual embarcada | 5 | 4 | 2 | 4 | 5 | 4 | 4 | 78 |

Cálculo: `soma(peso × nota / 5)`.

## Justificativa histórica da escolha

### Aderência

O perfil público conecta mecatrônica, ESP32, IoT, IA, robótica e produto orientado a evidência. O monitor usa todos esses elementos sem depender de uma aplicação institucional externa.

### Fabricação

A PCB integra MCU, sensor, USB e interfaces; a PCBA evidencia montagem; o gabinete/fixture evidencia impressão 3D. O processo de pedido e DFM entra na narrativa sem ser um anúncio desconectado.

### Validação

O protótipo admite estados controlados, protocolo por sessão, baseline, holdout e métricas de falso alerta, latência e memória.

### Diferenciação

Um novo monitor ambiental repetiria parte da narrativa do SafeCafe. O monitor de condição aproxima IA, hardware físico e decisão operacional em um domínio ainda não central no portfólio.

## Alternativas preservadas

- temperatura e corrente podem entrar como expansão do conceito vencedor;
- a fixture pode ser aplicada a um motor de robô, sem transformar a ArtRobots em parceira formal;
- visão computacional pode documentar o ensaio no futuro, mas não integra o MVP.

## Reabertura executada

A decisão foi reaberta em 2026-07-12 após o usuário informar que a ideia não o agradava e identificar pouco movimento/impacto visual como causa principal. Nenhum requisito técnico desta V1 autoriza execução enquanto a V2 estiver aberta.
