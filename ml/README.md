# Machine Learning

Status: `historical_v1_on_hold`

> Plano de ML do monitor de condição V1. A V2 exige primeiro um baseline útil sem IA; modalidade, dados e métricas serão definidos após `CONCEPT-SELECTED`.

## Objetivo histórico

Comparar um baseline simples com um modelo TinyML para detectar mudança de condição em sessões físicas independentes.

## Ordem obrigatória

1. congelar protocolo e unidade de split;
2. coletar e validar sessões;
3. dividir por sessão;
4. implementar baseline;
5. treinar e ajustar somente em treino/validação;
6. converter e testar vetor de ouro;
7. congelar modelo, features e limiar;
8. executar holdout;
9. medir no dispositivo;
10. publicar resultado e limites.

## Artefatos futuros

- `features/`: implementação compartilhada ou especificação;
- `training/`: pipeline reproduzível;
- `models/`: modelo versionado e manifest;
- `reports/`: avaliação por sessão e dispositivo;
- `golden_vectors/`: paridade host/edge.

## Manifesto mínimo do modelo

- ID e versão;
- dataset e hashes;
- sessões por split;
- transformação e features;
- arquitetura e quantização;
- limiar;
- métricas por classe/sessão;
- latência, RAM, flash e tamanho;
- compatibilidade de firmware;
- limitações e uso proibido.

Acurácia de fonte externa não é baseline deste projeto.
