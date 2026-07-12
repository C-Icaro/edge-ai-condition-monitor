# Notation

Status: `project_v1`

| prefixo | artefato | exemplo |
| --- | --- | --- |
| `GAP-*` | lacuna de decisão | `GAP-20260712-001` |
| `SEARCH-*` | log de busca | `SEARCH-20260712-001` |
| `SRC-*` | fonte auditada | `SRC-20260712-003` |
| `EVD-*` | evidência atômica | `EVD-20260712-003` |
| `CLAIM-*` | afirmação falsificável | `CLAIM-20260712-001` |
| `DEC-*` | decisão | `DEC-20260712-001` |
| `REQ-*` | requisito | `REQ-ML-002` |
| `RISK-*` | risco | `RISK-004` |
| `TEST-*` | teste planejado | `TEST-SPLIT-001` |
| `RESULT-*` | resultado executado | `RESULT-ML-HOLDOUT-001` |

## Estados

- `registered`;
- `verified`;
- `planned`;
- `implemented`;
- `tested`;
- `validated`;
- `rejected`;
- `published`.

## Datas

Usar ISO 8601. Datas de acesso e de estoque são obrigatórias porque conteúdo e inventário mudam.

## Claims

Cada claim declara:

- texto;
- escopo;
- fontes/evidências;
- força;
- falsificador;
- decisão afetada;
- interpretação proibida.
