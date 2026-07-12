# Test Plan

Status: `historical_v1_on_hold`

> Plano do monitor de condição V1. Nenhum teste abaixo está autorizado ou pré-registrado para o conceito futuro. O plano será substituído após `CONCEPT-SELECTED`.

## Regra histórica

Resultados só existem em `RESULT-*` após execução. Números neste documento são critérios ou metas.

## Bancada

- motor ou ventilador DC de 5–24 V;
- fonte com limitação de corrente;
- guarda física transparente;
- fixture rígida e método de torque/fixação registrados;
- referência de rotação quando disponível;
- sensor e dispositivo sincronizados por contador/timestamp;
- parada acessível sem cruzar partes móveis.

## Condições controladas candidatas

- `normal`: montagem nominal e carga estável;
- `imbalance`: massa pequena, fixada e limitada por protocolo;
- `loose_mount`: condição de fixação reproduzível, sem risco de desprendimento;
- `flow_restriction`: somente para ventilador e dentro de limites térmicos.

Não induzir dano de rolamento nem operar até falha no MVP.

## Estratégia de dados

- unidade de split: sessão física completa;
- uma sessão começa após nova montagem, reinício ou mudança de condição;
- janelas derivadas da mesma sessão permanecem no mesmo split;
- treino, validação e teste usam sessões distintas;
- holdout é congelado antes de tuning;
- dados inválidos são preservados com motivo, não apagados silenciosamente.

## Plano de testes

| test_id | objetivo | método | critério inicial | evidência |
| --- | --- | --- | --- | --- |
| `TEST-ACQ-001` | validar aquisição | capturar contador e timestamps | perdas, taxa e jitter reportados | `RESULT-ACQ-001` |
| `TEST-FEAT-001` | validar features | vetores sintéticos + captura conhecida | tolerância numérica definida no código | `RESULT-FEAT-001` |
| `TEST-BRINGUP-001` | validar MCU/USB | inspeção, corrente e flash | boot repetível sem aquecimento anormal | `RESULT-BRINGUP-001` |
| `TEST-BRINGUP-002` | validar sensor | WHO_AM_I/autoteste/captura | sensor identificado e dados plausíveis | `RESULT-BRINGUP-002` |
| `TEST-POWER-001` | validar alimentação | medir rails em idle e carga | dentro dos limites dos datasheets | `RESULT-POWER-001` |
| `TEST-ML-001` | validar baseline | holdout por sessão | resultado e falso alerta reportados | `RESULT-ML-BASELINE-001` |
| `TEST-ML-002` | validar inferência embarcada | vetor de ouro e captura | saída compatível e versão correta | `RESULT-ML-EDGE-001` |
| `TEST-ML-003` | comparar modelos | mesmo holdout e features | tabela sem cherry-picking | `RESULT-ML-COMPARE-001` |
| `TEST-ML-004` | medir operação nominal | sessão de 30 min | alvo de falso alerta < 5% | `RESULT-ML-NOMINAL-001` |
| `TEST-ML-005` | medir estados controlados | sessões holdout | alvo F1 macro >= 0,85 se classificador | `RESULT-ML-HOLDOUT-001` |
| `TEST-PERF-002` | medir latência/memória | instrumentação no MCU | p95 alvo <= 250 ms pós-janela | `RESULT-PERF-001` |
| `TEST-IOT-001` | validar MQTT | broker local e sequência conhecida | schema válido e ordem documentada | `RESULT-IOT-001` |
| `TEST-OFFLINE-001` | validar degradação | derrubar Wi-Fi/broker | inferência e LED continuam | `RESULT-OFFLINE-001` |
| `TEST-RF-MECH-001` | validar montagem/antena | orientações e repetição | sem interferência mecânica evidente; RSSI reportado | `RESULT-RF-MECH-001` |
| `TEST-SAFETY-001` | validar limites | checklist pré-ensaio | nenhum teste fora de baixa tensão/guarda | `RESULT-SAFETY-001` |
| `TEST-REPRO-001` | validar reprodução | ambiente limpo | build e protocolo executáveis | `RESULT-REPRO-001` |
| `TEST-UI-001` | validar indicação local | injetar estados conhecidos | estado correto sem depender de rede | `RESULT-UI-001` |
| `TEST-VERSION-001` | validar versões no dispositivo | consultar USB e MQTT | hardware, firmware, features e modelo identificáveis | `RESULT-VERSION-001` |
| `TEST-VERSION-002` | validar linhagem do modelo | reconciliar manifest, hash e firmware | origem e compatibilidade completas | `RESULT-VERSION-002` |
| `TEST-DATA-001` | validar captura USB | capturar sessão conhecida | schema válido, contagem íntegra e sem segredo | `RESULT-DATA-CAPTURE-001` |
| `TEST-DATA-002` | validar metadados | auditar manifest de sessões | campos obrigatórios completos | `RESULT-DATA-METADATA-001` |
| `TEST-SPLIT-001` | validar unidade de split | comparar IDs de sessão entre splits | interseção vazia | `RESULT-SPLIT-001` |
| `TEST-SPLIT-002` | proteger holdout | auditar logs e hashes | teste não usado em tuning | `RESULT-SPLIT-002` |
| `TEST-SEC-001` | validar provisionamento | ambiente limpo e configuração de exemplo | rede configurável sem segredo rastreado | `RESULT-SEC-001` |
| `TEST-SEC-002` | procurar segredos | scanner e revisão de arquivos rastreados | zero segredo detectado | `RESULT-SEC-002` |
| `TEST-EXP-001` | validar expansão opcional | detectar sensor suportado e sua ausência | falha segura e interface documentada | `RESULT-EXP-001` |
| `TEST-POWER-002` | validar proteção e transientes | inspeção e medição de eventos previstos | limites de datasheet respeitados | `RESULT-POWER-002` |
| `TEST-DFT-001` | validar pontos de teste | acessar cada net prevista | medição possível sem contato inseguro | `RESULT-DFT-001` |
| `TEST-MFG-001` | validar stack de PCB | conferir pedido e pacote | FR-4/camadas/regras iguais ao aprovado | `RESULT-MFG-001` |
| `TEST-PERF-001` | medir boot | 30 ciclos cronometrados | meta de até 10 s e falhas reportadas | `RESULT-PERF-BOOT-001` |
| `TEST-CLAIM-001` | auditar interpretação do escore | revisar UI, logs e conteúdo | nenhuma inferência causal não suportada | `RESULT-CLAIM-001` |
| `TEST-CLAIM-002` | auditar estados de evidência | revisar documentação pública | metas, simulações e resultados separados | `RESULT-CLAIM-002` |
| `TEST-BOM-001` | auditar BOM | reconciliar EDA, fabricante, LCSC e estoque | todos os itens montados verificados e datados | `RESULT-BOM-001` |
| `TEST-PACKAGE-001` | validar pacote de fabricação | comparar fonte, Gerber, BOM e CPL | designators e revisão coerentes | `RESULT-PACKAGE-001` |
| `TEST-PACKAGE-002` | validar imutabilidade | gerar manifest e SHA-256 | hash reproduzido antes do pedido | `RESULT-PACKAGE-002` |
| `TEST-EDA-001` | validar regras elétricas/físicas | executar ERC, DRC e DFM | zero erro não justificado | `RESULT-EDA-001` |
| `TEST-CPL-001` | validar montagem | revisar preview, lado, rotação e polaridade | todas as posições aprovadas | `RESULT-CPL-001` |

## Métricas

Quando aplicável, reportar:

- precisão, revocação e F1 por classe;
- matriz de confusão;
- taxa de falso alerta por janela e por episódio;
- latência p50/p95/p99;
- RAM, flash e tamanho do modelo;
- taxa de amostragem efetiva, jitter e perdas;
- repetibilidade entre remontagens;
- desempenho do baseline e TinyML no mesmo split.

## Interpretação proibida

- não chamar diferença de bancada de defeito industrial;
- não generalizar para motores, cargas ou montagens não testados;
- não usar janelas aleatórias como independentes se vêm da mesma sessão;
- não esconder classe ou sessão com desempenho baixo;
- não ajustar limiar no holdout e reportá-lo como teste final.

## Decisão

- `pass`: critérios críticos atendidos dentro do escopo;
- `conditional`: funciona, mas meta secundária falha e limite é publicável;
- `iterate`: falha corrigível exige nova revisão;
- `stop`: segurança, prazo, custo ou validade impedem continuidade.
