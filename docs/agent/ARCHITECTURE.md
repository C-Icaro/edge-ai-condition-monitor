# ARCHITECTURE

Status: `historical_v1_on_hold`

> A arquitetura técnica abaixo pertence ao monitor de condição V1. Não executar nem reutilizar como padrão até `CONCEPT-SELECTED`. A arquitetura operacional do repositório continua válida.

## Arquitetura operacional do repositório

```text
research_library -> decisions -> requirements -> discipline sources
                 -> tests -> results -> content -> release
```

- `research_library/` registra fontes, claims, gaps e lastro.
- `DECISIONS.md` registra escolhas e alternativas.
- `docs/product/REQUIREMENTS.md` transforma decisões em critérios testáveis.
- pastas de disciplina guardam fontes técnicos e artefatos gerados.
- `docs/agent/EVIDENCE_LOG.md` promove outputs observados.
- `docs/partnership/` separa obrigação comercial de conclusão técnica.

## Arquitetura técnica histórica V1

```text
vibração -> sensor SPI -> ESP32-S3 -> janela -> features/FFT
                                         |-> baseline/TinyML -> escore
                                         |-> LED/botão
                                         |-> MQTT -> dashboard
                                         |-> USB -> captura/calibração
```

Temperatura e corrente entram somente por interfaces de expansão se passarem pelos gates de escopo e segurança.

## Fluxos

### Inferência

1. coletar janela com timestamp e metadados;
2. validar integridade da janela;
3. extrair features versionadas;
4. executar baseline e/ou modelo versionado;
5. produzir escore, limiar, estado e evidência;
6. atuar apenas em indicador local e mensagem;
7. registrar falha de conectividade sem bloquear inferência local.

### Treino

1. coletar sessões físicas independentes;
2. preservar dados brutos fora do Git quando grandes;
3. gerar manifesto e hashes;
4. dividir por sessão antes de criar janelas;
5. ajustar no treino e validar sem tocar o teste;
6. congelar modelo, limiar e versão;
7. avaliar uma vez no holdout e registrar resultado.

### Fabricação

`source EDA -> ERC/DRC -> export -> DFM -> Gerber/BOM/CPL -> revisão -> hash -> pedido`

## Decisões históricas suspensas

- EasyEDA Pro versus KiCad;
- sensor principal e taxa alvo;
- protocolo MQTT;
- dashboard local ou hospedado;
- fixture e método de acoplamento;
- sensor de expansão da revisão B.
