# QA_BANK

Status: `active`

## Smoke tests do repositório

```powershell
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

## QA de rastreabilidade

- toda decisão aceita aponta para evidência;
- todo requisito crítico aponta para teste;
- toda métrica pública aponta para `RESULT-*`;
- toda fonte informa data e nível de auditoria;
- metas estão rotuladas como metas, não resultados;
- parceria continua não confirmada até evidência escrita.

## QA de fabricação

- datasheets e footprints revisados;
- estoque e códigos LCSC datados;
- ERC sem erro não justificado;
- DRC sem erro não justificado;
- DFM revisado;
- Gerber visualizado em ferramenta independente;
- BOM e CPL reconciliados com designators;
- polaridade, rotação e lado conferidos;
- revisão e hash do pacote registrados.

## QA de firmware e ML

- build reproduzível;
- configuração sem segredo versionado;
- taxa de amostragem e jitter medidos;
- falha de sensor e rede tratadas;
- split por sessão verificado;
- baseline e TinyML comparados;
- latência, memória, falso alerta e limitações reportados.

## QA de conteúdo

- apoio recebido descrito com precisão;
- marca aparece na primeira metade quando exigido;
- duração, hashtags, marcação e link conferidos;
- cupom/link oficial recebido diretamente da JLCPCB;
- conteúdo técnico aprovado pelo autor;
- revisão comercial concluída com margem;
- nenhum resultado foi alterado para fins promocionais.

## Lacunas atuais

- sem aceite da parceria;
- sem hardware;
- sem decisão de EDA;
- sem BOM auditada;
- sem prova de viabilidade;
- sem dataset ou resultado;
- canal principal ainda não definido por analytics.
