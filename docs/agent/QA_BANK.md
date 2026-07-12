# QA_BANK

Status: `active`

## Smoke tests do repositório

```powershell
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

## QA de discovery V2

- nenhum conceito é declarado selecionado antes do ranking e da prova das finalistas;
- feedback de vontade autoral tem prioridade sobre pontuação derivada;
- cada opção informa baseline útil sem IA;
- duas finalistas recebem storyboard, BOM preliminar e prova filmada de movimento;
- rascunho V1 permanece explicitamente bloqueado para envio;
- artefatos técnicos V1 permanecem históricos e não executáveis.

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

## QA de firmware e IA após `CONCEPT-SELECTED`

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

- sem ranking das duas finalistas;
- sem storyboard/BOM/prova filmada das finalistas;
- sem conceito ou MVP selecionado;
- sem aceite da parceria;
- sem hardware, stack, EDA ou BOM definidos;
- sem resultado;
- canal principal ainda não definido por analytics.
