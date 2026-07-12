# PROJECT_CONTROL

Status: `proposal_ready`

Última atualização: 2026-07-12

## Missão

Entregar um protótipo aberto, seguro e reproduzível de monitoramento de condição por vibração, adequado para demonstrar engenharia de PCB, edge AI, IoT e fabricação digital em uma colaboração transparente.

## Questão-macro

É possível construir e documentar, no escopo de uma colaboração de pequeno porte, um nó ESP32-S3 que detecte mudanças controladas no padrão vibracional de uma bancada de baixa tensão e apresente a evidência sem prometer diagnóstico industrial?

## Hipótese de valor

Um dispositivo vibration-first que processa sinais localmente e explica o alerta por atributos observáveis gera conteúdo técnico mais diferenciador e reutilizável do que outro monitor ambiental genérico, mantendo escopo compatível com uma PCB pequena e um mês de validação após o recebimento.

## Usuários iniciais

- estudante ou maker testando motores e ventiladores de baixa tensão;
- equipe universitária de robótica em bancada de prototipagem;
- educador demonstrando sensores, FFT, TinyML e IoT;
- desenvolvedor avaliando uma arquitetura aberta de monitoramento.

A ArtRobots não é parte formal do projeto até autorização e definição de responsabilidades.

## Escopo

Inclui:

- bancada supervisionada de 5–24 V;
- vibração triaxial como sinal principal;
- PCB customizada com ESP32-S3;
- features determinísticas e modelo TinyML comparável;
- alerta local, MQTT e dashboard;
- gabinete/fixação 3D;
- arquivos de fabricação e reprodução;
- negociação de kit ou verba de produção audiovisual para viabilizar a entrega;
- artigo e conteúdo audiovisual após validação.

Exclui:

- rede elétrica e máquinas industriais em produção;
- comando de segurança ou desligamento autônomo;
- diagnóstico certificado de rolamento, desalinhamento ou desgaste;
- vida útil remanescente;
- integração obrigatória de corrente/temperatura na revisão A;
- coleta com seres humanos ou dados pessoais;
- uso formal da ArtRobots sem aceite;
- publicação ou pedido sem autorização.

## Estado por frente

| Frente | Estado | Próximo gate |
| --- | --- | --- |
| Parceria | `proposed` | aceite escrito de escopo e apoio técnico/audiovisual |
| Produto | `planned` | confirmação das premissas com parceiro |
| Hardware | `proposed` | prova de viabilidade e auditoria de BOM |
| Firmware | `proposed` | placa/sensor de desenvolvimento definidos |
| Dados/ML | `planned` | protocolo pré-registrado |
| Dashboard | `proposed` | contrato MQTT definido |
| Mecânica | `proposed` | envelope da PCB e fixture definidos |
| Conteúdo | `planned` | canal e apoio confirmados |

## Gates

| Gate | Condição de saída | Estado |
| --- | --- | --- |
| `PARTNER-CONFIRMED` | escopo, apoio técnico/audiovisual, modalidade, propriedade, logística, prazo e direitos confirmados por escrito | bloqueado |
| `FEASIBILITY-PASS` | aquisição e baseline executam em módulos de desenvolvimento | bloqueado |
| `BOM-FROZEN` | estoque, LCSC, datasheets, custo e alternativas auditados | bloqueado |
| `FABRICATION-READY` | ERC, DRC, DFM, Gerber, BOM e CPL aprovados | bloqueado |
| `BRINGUP-PASS` | alimentação, USB, MCU, sensor e interfaces passam | bloqueado |
| `DATASET-FROZEN` | protocolo, sessões, labels e split congelados | bloqueado |
| `MODEL-VALIDATED` | baseline e TinyML avaliados no holdout | bloqueado |
| `CONTENT-APPROVED` | checklist técnico, divulgação e revisão concluídos | bloqueado |
| `PUBLISHED` | URLs e evidências públicas registradas | bloqueado |

## KPIs do MVP

Metas, não resultados:

- 100% dos requisitos críticos ligados a teste;
- taxa de amostragem real e jitter medidos;
- inferência local com latência e memória reportadas;
- F1 macro alvo de 0,85 para estados controlados, se houver classificador;
- taxa de falso alerta alvo inferior a 5% em sessão nominal estável de 30 minutos;
- zero amostra do mesmo ensaio físico em treino e teste;
- zero alegação pública sem `RESULT-*`;
- pacote de fabricação reproduzível e versionado;
- após o recebimento integral do hardware e apoio audiovisual acordados, conteúdo enviado para revisão até D+25 e publicação alvo até D+30.

As metas podem ser revisadas antes de `DATASET-FROZEN`; depois disso, mudanças exigem nova versão e justificativa.

## Próxima decisão

Autorizar ou editar a resposta proposta em `docs/partnership/RESPONSE_DRAFT.md`.
