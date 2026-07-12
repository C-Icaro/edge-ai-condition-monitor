# RISK_LOG

Status: `active`

Escala: probabilidade e impacto de 1 a 5. Exposição = probabilidade × impacto.

| risk_id | risco | P | I | exposição | mitigação/gate | estado |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `RISK-001` | escopo exceder um mês após recebimento | 4 | 5 | 20 | vibration-first, D+25 para revisão, expansões fora da revisão A | aberto |
| `RISK-002` | sensor ou ESP32 indisponível para PCBA | 4 | 4 | 16 | auditar estoque e alternativas antes de `BOM-FROZEN` | aberto |
| `RISK-003` | montagem mecânica contaminar o sinal | 4 | 4 | 16 | fixture rígida, torque/método registrados e teste de repetibilidade | aberto |
| `RISK-004` | vazamento entre treino e teste inflar métricas | 3 | 5 | 15 | split por sessão antes do janelamento e holdout congelado | aberto |
| `RISK-005` | anomalias controladas causarem projeção ou contato | 3 | 5 | 15 | baixa tensão, guarda, fixação, limites e supervisão | aberto |
| `RISK-006` | revisão de conteúdo comprimir o prazo | 3 | 4 | 12 | enviar até D+25; pedir confirmação de SLA | aberto |
| `RISK-007` | apoio comercial ficar abaixo do custo real | 3 | 4 | 12 | orçamento e responsabilidades por escrito antes do pedido | aberto |
| `RISK-008` | uso de “IA” superar a evidência | 3 | 4 | 12 | baseline obrigatório, resultados completos e limites explícitos | aberto |
| `RISK-009` | mencionar ArtRobots sem autorização institucional | 2 | 5 | 10 | manter fora do escopo formal até aceite | aberto |
| `RISK-010` | frete, imposto ou atraso iniciar prazo ambíguo | 3 | 3 | 9 | definir D+0 como recebimento integral e responsabilidades | aberto |
| `RISK-011` | EasyEDA facilitar integração mas reduzir portabilidade | 3 | 3 | 9 | exportar fontes e artefatos; comparar com KiCad | aberto |
| `RISK-012` | falso alerta reduzir confiança na demonstração | 3 | 4 | 12 | baseline nominal longo, histerese e meta explícita | aberto |

## Stop conditions de bancada

Interromper imediatamente se ocorrer:

- deslocamento da bancada, guarda ou fixture;
- peça solta ou risco de projeção;
- aquecimento, odor, fumaça ou corrente inesperada;
- ruído mecânico abrupto fora do ensaio planejado;
- perda de controle da velocidade;
- toque necessário próximo a parte móvel energizada.
