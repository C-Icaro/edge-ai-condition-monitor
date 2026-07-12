# Edge AI Condition Monitor

Nó aberto de monitoramento de condição para motores, ventiladores e pequenas bancadas mecatrônicas, combinando PCB customizada, ESP32-S3, sensoriamento de vibração, inferência TinyML, conectividade IoT e gabinete fabricável.

Status: `proposal_ready`

> A colaboração com a JLCPCB está em negociação. Este repositório não afirma patrocínio, fabricação concluída, protótipo funcional ou desempenho de IA já validado.

## Decisão que o projeto suporta

O operador precisa inspecionar agora um equipamento de baixa tensão porque seu padrão de vibração se afastou do comportamento nominal?

O MVP produzirá um **escore de anomalia e evidências observáveis**, não diagnóstico industrial, previsão de vida útil, certificação de segurança ou comando autônomo de desligamento.

## Conceito selecionado

O sistema proposto reúne:

- PCB de duas camadas com ESP32-S3, sensor triaxial de vibração, USB-C, indicação local e interfaces de expansão;
- firmware para aquisição, extração de atributos, inferência local e publicação MQTT;
- pipeline reproduzível para dados, baseline determinístico e modelo TinyML;
- dashboard para estado, evidência, versão do modelo e alertas;
- gabinete e fixação rígida imprimíveis em 3D;
- bancada de baixa tensão com anomalias controladas e protocolo de segurança;
- arquivos abertos de projeto, fabricação, montagem, teste e reprodução.

## Por que este projeto

A escolha foi guiada por evidências públicas do portfólio de Carlos Icaro Paiva: engenharia de produto, mecatrônica, Arduino/ESP32, IoT, robótica, IA aplicada, visão computacional e produtos que explicitam evidências e limites. O conceito também permite demonstrar PCB, PCBA e impressão 3D de forma natural.

A matriz comparativa está em `docs/product/CONCEPT_SELECTION.md` e o lastro está em `research_library/evidence_matrices/EVMATRIX-20260712-001.md`.

## Cadeia de rastreabilidade

`oportunidade -> evidência -> decisão -> requisito -> projeto -> protótipo -> verificação -> conteúdo -> revisão -> publicação -> aprendizado`

Nenhuma etapa posterior promove uma hipótese de etapa anterior sem evidência registrada.

## Escopo do primeiro MVP

Inclui monitoramento por vibração em bancada de 5–24 V, conectividade Wi-Fi, processamento local, alerta explicável, dataset versionado e demonstração ponta a ponta.

Exclui rede elétrica, máquinas industriais em produção, atuação automática, diagnóstico de falha específica, estimativa de vida útil remanescente, certificação e coleta de dados pessoais.

## Entregáveis planejados

- fonte do esquemático e layout;
- Gerber, BOM com códigos LCSC e CPL/Pick-and-Place;
- firmware reproduzível;
- fonte e artefato versionado do modelo;
- protocolo, dataset e resultados de validação;
- fonte do dashboard;
- CAD e instruções do gabinete;
- guia de montagem, bring-up e reprodução;
- artigo técnico e conteúdo audiovisual com transparência de patrocínio;
- limitações, falhas encontradas e decisões de revisão.

## Estrutura

- `docs/agent/`: controle, arquitetura operacional, riscos, QA e tarefas;
- `docs/partnership/`: briefing, proposta, conteúdo e transparência;
- `docs/product/`: oportunidade, requisitos, arquitetura, BOM, segurança, testes e roadmap;
- `research_library/`: fontes, gaps, claims e matriz de evidências;
- `hardware/`, `firmware/`, `ml/`, `dashboard/`, `mechanical/`: fontes técnicos por disciplina;
- `data/`: contrato de dados e datasets permitidos;
- `media/`: plano e evidências de conteúdo;
- `scripts/` e `tests/`: cama mínima de validação do repositório.

## Entrada para agentes

Leia nesta ordem:

1. `AGENTS.md`;
2. `SYSTEM_PROMPT.md`;
3. `docs/agent/AI_ONBOARDING.md`;
4. `docs/agent/PROJECT_CONTROL.md`;
5. `TASKS.md`;
6. `docs/agent/RISK_LOG.md`;
7. `research_library/evidence_matrices/EVMATRIX-20260712-001.md`.

## Validação local

Requer Python 3.10 ou superior e não instala dependências.

```powershell
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

## Transparência da parceria

Se a parceria for formalizada, toda publicação deverá informar claramente o apoio recebido. Revisão prévia da JLCPCB será tratada como revisão de marca e fatos comerciais; resultados técnicos, métricas, falhas e limites não serão inventados nem ocultados.

## Licença

O conteúdo atual é disponibilizado sob a licença MIT. Antes da primeira liberação de arquivos de hardware, `DEC-20260712-005` exige confirmar se o hardware migrará para CERN-OHL-P-2.0, mantendo software em MIT e documentação em CC BY 4.0.
