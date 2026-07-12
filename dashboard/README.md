# Dashboard

Status: `historical_v1_on_hold`

> Interface do monitor de condição V1. A V2 pode exigir web control, calibração ou outra jornada; não implementar antes de `CONCEPT-SELECTED`.

## Decisão histórica suportada

Qual dispositivo entrou em estado `inspect`, qual sinal sustenta o alerta, qual versão produziu a decisão e a conexão está saudável?

## MVP

- estado atual e qualidade da janela;
- escore e limiar;
- atributos principais;
- histórico curto de alertas;
- versões de hardware, firmware, features e modelo;
- estado da conexão;
- aviso explícito de que o sistema não fornece diagnóstico.

## Contrato

Consumir o schema em `docs/product/TECHNICAL_ARCHITECTURE.md`. Não inventar dados não recebidos. Fixtures sintéticas devem ser marcadas como sintéticas.

## Decisão pendente

Comparar dashboard local simples com uma interface web hospedada. A escolha deve respeitar prazo, reprodução e privacidade.
