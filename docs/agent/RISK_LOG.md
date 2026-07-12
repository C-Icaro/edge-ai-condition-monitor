# RISK_LOG

Status: `active`

Escala: probabilidade e impacto de 1 a 5. Exposição = probabilidade × impacto.

| risk_id | risco | P | I | exposição | mitigação/gate | estado |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `RISK-001` | escopo exceder um mês após recebimento | 4 | 5 | 20 | congelar um movimento principal e uma função útil; extensões fora da revisão A | aberto |
| `RISK-002` | MCU, atuador ou driver selecionado ficar indisponível para PCBA | 4 | 4 | 16 | auditar somente após `CONCEPT-SELECTED` e antes de `BOM-FROZEN` | bloqueado |
| `RISK-003` | montagem mecânica contaminar o sinal | 4 | 4 | 16 | risco do monitor V1, sem ação na discovery | suspenso_v1 |
| `RISK-004` | vazamento entre treino e teste inflar métricas | 3 | 5 | 15 | risco do monitor V1; redefinir conforme modalidade da IA escolhida | suspenso_v1 |
| `RISK-005` | anomalias controladas causarem projeção ou contato | 3 | 5 | 15 | risco do monitor V1, substituído pelos guardrails gerais de movimento | suspenso_v1 |
| `RISK-006` | revisão de conteúdo comprimir o prazo | 3 | 4 | 12 | enviar até D+25; pedir confirmação de SLA | aberto |
| `RISK-007` | apoio comercial ficar abaixo do custo real | 3 | 4 | 12 | BOM e responsabilidades por escrito antes do pedido | aberto |
| `RISK-008` | uso de “IA” ser ornamental ou superar a evidência | 4 | 4 | 16 | baseline útil sem IA; remover feature se não melhorar decisão/experiência | aberto |
| `RISK-009` | mencionar ArtRobots sem autorização institucional | 2 | 5 | 10 | manter fora do escopo formal até aceite | aberto |
| `RISK-010` | frete, imposto ou atraso iniciar prazo ambíguo | 3 | 3 | 9 | definir D+0 como recebimento integral e responsabilidades | aberto |
| `RISK-011` | congelar EDA antes de conhecer o conceito | 3 | 3 | 9 | decisão bloqueada até `CONCEPT-SELECTED` | bloqueado |
| `RISK-012` | falso alerta reduzir confiança na demonstração | 3 | 4 | 12 | risco do monitor V1; redefinir conforme modalidade escolhida | suspenso_v1 |
| `RISK-013` | matriz substituir vontade real do autor | 4 | 5 | 20 | ranking explícito do usuário e decisão final humana | aberto |
| `RISK-014` | movimento funcionar, mas parecer fraco em vídeo | 4 | 4 | 16 | storyboard e prova filmada antes da seleção | aberto |
| `RISK-015` | mecanismo causar pinçamento, colisão ou projeção | 3 | 5 | 15 | limites, guarda/fixação, baixa energia e parada acessível | aberto |
| `RISK-016` | duas finalistas avançarem sem utilidade pós-parceria | 3 | 4 | 12 | declarar uso recorrente e baseline sem IA antes da escolha | aberto |
| `RISK-017` | complexidade mecânica impedir protótipo no prazo | 4 | 5 | 20 | provar um módulo/eixo; limitar graus de liberdade na revisão A | aberto |

## Stop conditions de bancada

Interromper imediatamente se ocorrer:

- deslocamento da base, guarda, ferramenta ou payload;
- peça solta ou risco de projeção;
- colisão, pinçamento, travamento ou curso fora do limite;
- aquecimento, odor, fumaça ou corrente inesperada;
- ruído mecânico abrupto;
- perda de controle de posição, velocidade ou torque;
- toque necessário dentro do envelope de movimento energizado.
