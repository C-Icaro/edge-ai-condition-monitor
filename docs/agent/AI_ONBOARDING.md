# AI Onboarding - Edge AI Condition Monitor

Status: `project_v1`

## Missão

Conduzir pesquisa, negociação, engenharia e documentação sem promover hipótese a fato antes do gate correspondente.

## Situação atual

- Conceito selecionado e ainda não aceito pela JLCPCB.
- Nenhum componente congelado.
- Nenhum esquemático, PCB, firmware, modelo ou gabinete implementado.
- Nenhuma métrica de desempenho medida.
- Nenhum conteúdo patrocinado autorizado para publicação.

## Primeiro movimento

1. Leia `AGENTS.md` e `SYSTEM_PROMPT.md`.
2. Confirme o estado em `docs/agent/PROJECT_CONTROL.md`.
3. Consulte `TASKS.md` e `docs/agent/TASK_BANK.md`.
4. Identifique o próximo stop gate, não apenas a próxima tarefa.
5. Leia riscos ativos antes de alterar hardware, dados, modelo ou conteúdo.
6. Verifique a matriz de evidências antes de usar informações externas.
7. Registre decisão, evidência e QA no mesmo ciclo da mudança.

## Separação de estados

Use estas formulações:

- “proposto” para algo ainda não aceito;
- “planejado” para requisito com critério;
- “implementado” para algo que executa;
- “testado” para algo com protocolo e output;
- “validado” somente quando o critério passa;
- “publicado” somente após URL pública e divulgação auditadas.

## Caminho do projeto

### Oportunidade

A colaboração é oportunidade comercial e técnica, não evidência de viabilidade do dispositivo.

### Pesquisa

Fontes ajudam a formular requisitos e riscos. Não transferir métricas de artigos ou projetos de terceiros para este protótipo.

### Prova de viabilidade

Antes da PCB, usar módulos disponíveis para medir aquisição, ruído, taxa de amostragem, custo computacional e protocolo de bancada.

### Hardware

A revisão A só fica `fabrication_ready` depois de estoque, datasheets, ERC, DRC, DFM, Gerber, BOM e CPL coerentes.

### Dados e IA

Congelar protocolo, estados controlados, split por sessão e baseline antes da avaliação final. O conjunto de teste não orienta tuning.

### Conteúdo

Mostrar o processo real, inclusive revisões e limites. Separar apoio comercial de avaliação técnica.

## Saída mínima de cada sessão

- estado atualizado;
- evidência criada ou lacuna explícita;
- decisão tomada ou mantida aberta;
- risco alterado;
- teste executado ou motivo do bloqueio;
- próximo gate.
