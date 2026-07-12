# JLCPCB AIoT Project Discovery

Exploração rastreável de um projeto aberto que combine PCB/PCBA, fabricação 3D, movimento físico, software e IA útil para uma possível colaboração com a JLCPCB.

Status: `concept_discovery_v2`

> A colaboração com a JLCPCB está em negociação. A seleção anterior foi reaberta a pedido do usuário. Este repositório não afirma patrocínio. Também não afirma conceito aprovado, fabricação concluída, protótipo funcional ou desempenho validado.

## Decisão atual

Qual projeto o autor realmente quer construir e mostrar, mantendo movimento/impacto visual, viabilidade, utilidade e integração natural dos serviços da JLCPCB?

## Estado da seleção

Nenhum conceito está selecionado.

Seis opções estão em investigação:

- MakerCam Motion Rig;
- Sketchbot Generative Drawing Robot;
- Moti Expressive Desk Robot;
- ServoLab Motion Bench;
- Inspectron PCB Stage;
- Kinetic Light Creature.

O monitor de condição vibration-first permanece apenas como candidato histórico da V1. A matriz corrigida, as fontes e o próximo gate estão em `docs/product/CONCEPT_EXPLORATION_V2.md` e `research_library/evidence_matrices/EVMATRIX-20260712-002.md`.

## Cadeia de rastreabilidade

`oportunidade -> evidência -> decisão -> requisito -> projeto -> protótipo -> verificação -> conteúdo -> revisão -> publicação -> aprendizado`

Nenhuma etapa posterior promove uma hipótese de etapa anterior sem evidência registrada.

## Escopo invariável do futuro MVP

Inclui movimento físico claramente filmável, PCB customizada, firmware reproduzível, peças 3D, baseline funcional sem IA, uma função de IA justificável quando aplicável, teste e documentação aberta.

Exclui pedido de fabricação, promessa técnica, envio do e-mail ou publicação antes da seleção e aprovação explícitas do conceito.

## Entregáveis planejados

- fonte do esquemático e layout;
- Gerber, BOM com códigos LCSC e CPL/Pick-and-Place;
- firmware e software reproduzíveis;
- artefatos de IA e dados quando fizerem parte do conceito escolhido;
- protocolo e resultados de validação;
- CAD e instruções das peças mecânicas;
- guia de montagem, bring-up e reprodução;
- artigo técnico e conteúdo audiovisual com transparência de apoio;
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
7. `docs/product/CONCEPT_EXPLORATION_V2.md`;
8. `research_library/evidence_matrices/EVMATRIX-20260712-002.md`.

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
