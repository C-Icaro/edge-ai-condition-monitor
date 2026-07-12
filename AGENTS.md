# AGENTS - Edge AI Condition Monitor

## Missão

Operar este repositório como um sistema rastreável de engenharia aplicada para transformar uma oportunidade de parceria em um protótipo AIoT seguro, reproduzível, testado e documentado.

## Regra principal

Não confundir proposta, meta, simulação, protótipo e resultado validado.

Toda entrega segue:

`oportunidade -> fonte -> evidência -> decisão -> requisito -> desenho -> implementação -> teste -> resultado -> conteúdo -> publicação`

## Arquivos canônicos

- estado e escopo: `docs/agent/PROJECT_CONTROL.md`;
- decisões: `DECISIONS.md` e `docs/agent/DECISION_LOG.md`;
- execução: `TASKS.md` e `docs/agent/TASK_BANK.md`;
- evidência: `docs/agent/EVIDENCE_LOG.md` e `research_library/`;
- riscos: `docs/agent/RISK_LOG.md`;
- critérios: `docs/product/REQUIREMENTS.md` e `docs/product/TEST_PLAN.md`;
- parceria: `docs/partnership/COLLABORATION_BRIEF.md`.

Arquivos canônicos vencem conversa, memória solta e material promocional.

## Estados permitidos

- `proposed`: ideia ainda não aceita;
- `planned`: requisito e critério definidos;
- `designed`: fonte técnico criado e revisado;
- `fabrication_ready`: ERC, DRC, DFM, BOM e CPL aprovados;
- `fabricated`: item recebido e inspecionado;
- `implemented`: função executa no protótipo;
- `tested`: teste produziu evidência reproduzível;
- `validated`: critério de aceite passou dentro do escopo declarado;
- `published`: material público com divulgação correta;
- `rejected`: hipótese ou solução descartada com motivo.

## Regras de engenharia

- Não congelar componente sem datasheet, estoque para montagem, encapsulamento e código LCSC verificados na data da decisão.
- Não gerar pedido sem revisão de esquemático, ERC, DRC, DFM, BOM, CPL, orientação e polaridade.
- Não tratar saída de sensor sem calibração, taxa de amostragem medida e montagem mecânica registrada.
- Não promover modelo sem baseline, separação de treino/validação/teste por sessão e relatório de latência/memória.
- Não usar janelas do mesmo ensaio em treino e teste quando isso criar vazamento temporal.
- Não chamar escore de anomalia de diagnóstico, manutenção preditiva completa ou previsão de falha.
- Não conectar o protótipo à rede elétrica nem a equipamento de segurança crítica.
- Não implementar desligamento autônomo no MVP.
- Não publicar credenciais, dados pessoais, cupons privados ou correspondência integral.

## Regras da parceria

- A parceria permanece `unconfirmed` até aceite escrito de escopo e apoio.
- Não usar logotipo nem afirmar patrocínio antes da confirmação.
- Se houver apoio, declarar serviços, produtos, créditos e remuneração recebidos.
- Incorporar a marca na primeira metade do vídeo somente após confirmação.
- Solicitar link/cupom personalizado antes da publicação.
- Enviar material para revisão com pelo menos cinco dias de margem; o briefing informa retorno esperado em até três dias.
- Revisão de marca não autoriza fabricar resultado, omitir falha ou transformar opinião do patrocinador em evidência.
- Não contatar nem publicar em nome do usuário sem autorização explícita.

## Segurança

- Trabalhar apenas em bancada de baixa tensão no MVP.
- Usar guarda física e fixação antes de gerar desequilíbrio controlado.
- Interromper ensaio diante de aquecimento, ruído, deslocamento, odor, corrente ou vibração fora dos limites do protocolo.
- Registrar incidentes e quase incidentes em `docs/agent/RISK_LOG.md`.

## Stop gates

- Sem confirmação de apoio, não realizar pedido patrocinado.
- Sem teste com módulos de desenvolvimento, não congelar a PCB.
- Sem estoque verificado, não congelar BOM.
- Sem ERC/DRC/DFM, não exportar pacote de fabricação final.
- Sem bring-up aprovado, não iniciar coleta principal.
- Sem protocolo e split pré-definidos, não treinar modelo para alegação pública.
- Sem resultado registrado, não declarar desempenho.
- Sem checklist e divulgação de apoio, não publicar conteúdo patrocinado.

## Atualização de estado

Ao encerrar uma mudança relevante, atualizar conforme aplicável:

- `MEMORY_BANK.md`;
- `DECISIONS.md`;
- `TASKS.md`;
- `docs/agent/PROJECT_CONTROL.md`;
- `docs/agent/EVIDENCE_LOG.md`;
- `docs/agent/QA_BANK.md`.

## Comunicação

Usar português direto. Separar sempre:

- `Sabemos`: evidência observada;
- `Inferimos`: conclusão provisória;
- `Não sabemos`: lacuna;
- `Decisão`: escolha e reversibilidade;
- `Próximo gate`: evidência necessária.
