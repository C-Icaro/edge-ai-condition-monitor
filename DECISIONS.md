# DECISIONS

Status: `active`

## DEC-20260712-001 - Selecionar monitor de condição vibration-first

- Data: 2026-07-12
- Estado: superado por `DEC-20260712-007`
- Decisão histórica: propor um nó AIoT para monitorar vibração de motores, ventiladores e pequenas bancadas de baixa tensão.
- Motivo: maior combinação de aderência ao perfil, visibilidade de PCB/PCBA/3D, testabilidade, apelo de conteúdo e diferenciação de portfólio.
- Alternativas rejeitadas: monitor ambiental, módulo robótico genérico e inspeção visual embarcada.
- Impacto: arquitetura centrada em ESP32-S3, acelerômetro triaxial, inferência local, MQTT e gabinete rígido.
- Evidência: `research_library/evidence_matrices/EVMATRIX-20260712-001.md`.

## DEC-20260712-002 - Evitar a promessa de manutenção preditiva completa

- Data: 2026-07-12
- Estado: suspenso com o candidato V1
- Decisão: comunicar o MVP como monitoramento de condição e detecção de anomalias.
- Motivo: um ensaio curto com falhas controladas não demonstra prognóstico, diagnóstico industrial ou vida útil remanescente.
- Alternativa rejeitada: usar “manutenção preditiva” como promessa principal de marketing.
- Impacto: requisitos, testes e conteúdo devem reportar escore, evidência e limites.

## DEC-20260712-003 - Manter a parceria como não confirmada

- Data: 2026-07-12
- Estado: aceito
- Decisão: não usar logotipo nem afirmar patrocínio até aceite escrito do conceito e do apoio.
- Motivo: a correspondência descreve possibilidades, mas não fixa orçamento, itens, quantidade ou remuneração.
- Impacto: toda divulgação está bloqueada pelo gate `PARTNER-CONFIRMED`.

## DEC-20260712-004 - Usar arquitetura modular e vibration-first

- Data: 2026-07-12
- Estado: suspenso com o candidato V1
- Decisão: integrar vibração na placa principal e expor interfaces para temperatura/corrente como expansão.
- Motivo: reduz risco elétrico, BOM e prazo sem impedir evolução multimodal.
- Alternativa rejeitada: integrar medição de corrente para qualquer faixa no primeiro layout.
- Impacto: o primeiro protótipo não pode alegar fusão multimodal se as expansões não forem implementadas e testadas.

## DEC-20260712-005 - Licença em duas etapas

- Data: 2026-07-12
- Estado: provisório
- Decisão: publicar o conteúdo inicial em MIT e decidir a licença dedicada de hardware antes da primeira liberação de CAD/EDA.
- Motivo: permitir abertura imediata sem escolher silenciosamente uma licença de hardware antes de haver arquivos de hardware.
- Opção preferida para avaliação: CERN-OHL-P-2.0 para hardware, MIT para software e CC BY 4.0 para documentação.
- Gate: `LICENSE-FREEZE` antes do release de fabricação.

## DEC-20260712-006 - EDA e stack permanecem decisões reversíveis

- Data: 2026-07-12
- Estado: aberto
- Decisão pendente: comparar EasyEDA Pro e KiCad após confirmar formato esperado e fluxo de montagem.
- Hipótese: EasyEDA Pro maximiza integração demonstrável com JLCPCB; KiCad maximiza reprodutibilidade aberta.
- Gate: decidir depois de `CONCEPT-SELECTED` e antes do primeiro esquemático canônico.

## DEC-20260712-007 - Reabrir a seleção por baixa vontade autoral

- Data: 2026-07-12
- Estado: aceito
- Decisão: retirar o monitor de condição do estado selecionado e investigar alternativas antes de enviar a proposta.
- Evidência: feedback direto do usuário e `EVMATRIX-20260712-002`.
- Critério corrigido: vontade autoral + movimento/impacto visual recebe peso 25/100.
- Direções escolhidas: robótica e mecanismos, ferramenta maker/laboratório e experiência criativa.
- Shortlist: MakerCam, Sketchbot, Moti, ServoLab, Inspectron e Kinetic Light Creature.
- Impacto: e-mail em espera; requisitos do monitor viram artefatos históricos; nenhum pedido ou conceito pode ser promovido.
- Gate: usuário escolhe duas finalistas, cada uma recebe storyboard, BOM preliminar e prova barata; só então uma decisão final é registrada.
