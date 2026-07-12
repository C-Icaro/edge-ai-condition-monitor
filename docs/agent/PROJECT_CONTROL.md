# PROJECT_CONTROL

Status: `concept_discovery_v2`

Última atualização: 2026-07-12

## Missão

Selecionar e validar um projeto aberto, seguro e reproduzível que combine movimento físico, PCB/PCBA, fabricação 3D e software/IA útil para uma colaboração transparente.

## Questão-macro

Qual conceito gera vontade autoral, movimento visualmente forte e uma demonstração clara, sem ultrapassar aproximadamente um mês de desenvolvimento após o recebimento?

## Evidência de preferência

- direções: robótica e mecanismos, ferramenta maker/laboratório e experiência criativa;
- rejeição da V1: pouco movimento ou impacto visual;
- estado: seis opções investigadas, nenhuma selecionada.

## Escopo da descoberta V2

Inclui:

- MakerCam, Sketchbot, Moti, ServoLab, Inspectron e Kinetic Light Creature;
- storyboard, BOM preliminar e prova barata para duas finalistas;
- PCB/PCBA e peças 3D como requisitos invariáveis;
- baseline útil sem IA antes de qualquer feature de IA;
- negociação de kit ou verba de produção audiovisual;
- documentação e conteúdo após seleção e validação.

Exclui:

- tratar pontuação interna como escolha do usuário;
- executar requisitos específicos do monitor V1;
- congelar EDA, MCU, sensores, atuadores ou BOM antes do conceito;
- envolver formalmente a ArtRobots sem autorização;
- enviar proposta, realizar pedido ou publicar sem autorização.

## Estado por frente

| Frente | Estado | Próximo gate |
| --- | --- | --- |
| Parceria | `on_hold` | conceito final aprovado pelo usuário |
| Produto | `discovery_v2` | duas finalistas escolhidas |
| Hardware | `blocked` | conceito e prova barata definidos |
| Firmware | `blocked` | conceito e arquitetura preliminar definidos |
| Dados/IA | `blocked` | papel da IA e baseline definidos |
| Interface | `blocked` | jornada da opção selecionada definida |
| Mecânica | `discovery_v2` | movimento unitário provado |
| Conteúdo | `planned` | storyboard da finalista aprovado |

## Gates

| Gate | Condição de saída | Estado |
| --- | --- | --- |
| `CONCEPT-SHORTLIST` | usuário escolhe duas finalistas | bloqueado |
| `FEASIBILITY-PASS` | storyboard, BOM e um movimento provado para cada finalista | bloqueado |
| `CONCEPT-SELECTED` | usuário escolhe uma opção e aprova seu MVP | bloqueado |
| `PARTNER-CONFIRMED` | conceito, apoio técnico/audiovisual, logística, prazo e direitos confirmados por escrito | bloqueado |
| `BOM-FROZEN` | estoque, datasheets, custo e alternativas auditados | bloqueado |
| `FABRICATION-READY` | ERC, DRC, DFM, Gerber, BOM e CPL aprovados | bloqueado |
| `BRINGUP-PASS` | alimentação, controle, movimento e interfaces passam | bloqueado |
| `CONTENT-APPROVED` | checklist técnico, divulgação e revisão concluídos | bloqueado |
| `PUBLISHED` | URLs e evidências públicas registradas | bloqueado |

## KPIs do MVP

Metas, não resultados:

- duas finalistas escolhidas explicitamente pelo usuário;
- storyboard de 30 segundos por finalista;
- BOM e risco preliminares por finalista;
- um movimento unitário filmável provado por finalista;
- função útil sem IA declarada;
- nenhuma escolha baseada apenas na pontuação da matriz;
- zero envio, pedido ou alegação pública antes de `CONCEPT-SELECTED`;
- depois da seleção, requisitos e métricas específicos serão versionados.

## Próxima decisão

Usuário escolher duas opções finalistas em `docs/product/CONCEPT_EXPLORATION_V2.md`.
