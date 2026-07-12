# TASK_BANK

Status: `historical_v1_on_hold`

> As tarefas abaixo pertencem ao monitor V1 e não estão autorizadas. O backlog ativo de discovery está em `TASKS.md`.

| task_id | tarefa | depende de | evidência de conclusão | estado |
| --- | --- | --- | --- | --- |
| `TASK-001` | revisar resposta à JLCPCB | conceito | aprovação do usuário | aberto |
| `TASK-002` | obter termos de apoio | `TASK-001` | resposta escrita registrada | bloqueado |
| `TASK-003` | escolher EDA | termos e fluxo | atualização `DEC-20260712-006` | aberto |
| `TASK-004` | auditar BOM candidata | EDA/requisitos | tabela com LCSC, estoque, data e custo | bloqueado |
| `TASK-005` | provar aquisição em dev kit | sensor disponível | `RESULT-FEASIBILITY-001` | aberto |
| `TASK-006` | congelar protocolo do dataset | `TASK-005` | versão assinada do protocolo | bloqueado |
| `TASK-007` | criar esquemático revisão A | `TASK-003..005` | fonte + review | bloqueado |
| `TASK-008` | criar PCB revisão A | `TASK-007` | DRC/DFM + review | bloqueado |
| `TASK-009` | gerar pacote de fabricação | `TASK-008` | Gerber/BOM/CPL + hash | bloqueado |
| `TASK-010` | aprovar e realizar pedido | `TASK-002,009` | order ID privado + resumo público | bloqueado |
| `TASK-011` | executar bring-up | recebimento | relatório e medições | bloqueado |
| `TASK-012` | coletar dataset | `TASK-006,011` | manifesto, hashes e sessões | bloqueado |
| `TASK-013` | avaliar baseline e TinyML | `TASK-012` | `RESULT-MODEL-001` | bloqueado |
| `TASK-014` | integrar dashboard | contrato MQTT | teste ponta a ponta | bloqueado |
| `TASK-015` | finalizar gabinete | envelope e fixture | CAD + teste de montagem | bloqueado |
| `TASK-016` | produzir conteúdo | resultados | draft com disclosure | bloqueado |
| `TASK-017` | revisão JLCPCB | `TASK-016` | feedback e disposition | bloqueado |
| `TASK-018` | publicar | `TASK-017` | URLs e checklist | bloqueado |
