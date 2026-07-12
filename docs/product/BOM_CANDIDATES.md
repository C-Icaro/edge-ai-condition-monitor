# BOM Candidates

Status: `historical_v1_on_hold`

> BOM candidata do monitor de condição V1. Não auditar, comprar nem reutilizar como BOM da V2. Uma nova lista será derivada somente após `CONCEPT-SELECTED`.

Nenhum item desta tabela está congelado. Não copiar códigos LCSC de exemplos de terceiros.

| função | candidato principal | alternativas | critério de escolha | estado |
| --- | --- | --- | --- | --- |
| MCU/radio | ESP32-S3-WROOM-1 com PSRAM adequada | variantes N8/N16 e R2/R8 compatíveis com orçamento | memória medida, USB, estoque PCBA, antena | auditar |
| vibração | ICM-42688-P | BMI270; LIS3DH; ADXL345; MPU-6050 para prova simples | faixa, ruído, taxa, SPI, biblioteca, estoque | auditar primeiro |
| regulador 3,3 V | LDO com corrente/transiente adequados | AP2112K; TLV75533; ME6211 ou equivalente validado | dropout, térmica, estabilidade e estoque | auditar |
| USB-C | receptáculo USB 2.0 com montagem robusta | modelo equivalente da biblioteca | footprint, ancoragem, estoque | auditar |
| ESD USB | array de baixa capacitância | USBLC6-2SC6 ou equivalente validado | datasheet, layout, estoque | auditar |
| boot/reset | botões SMD | alternativas basic parts | ergonomia e montagem | auditar |
| indicação | LED RGB ou LEDs discretos | LED único + padrões | GPIO, consumo e legibilidade | decidir |
| expansão | conector I2C/GPIO/ADC | JST-SH, JST-GH ou header | robustez, disponibilidade e gabinete | decidir |
| temperatura externa | conector para sonda digital | sensor I2C em placa filha | contato térmico e isolamento | revisão B |
| corrente baixa tensão | placa filha apropriada à faixa | INA226 ou sensor Hall validado | faixa, perda, isolamento e segurança | revisão B |
| passivos | 0603/0805 preferencialmente basic parts | 0402 apenas com justificativa | custo, PCBA e retrabalho | auditar |
| fixture | inserto roscado, parafuso ou adesivo rígido | base magnética somente após teste | repetibilidade do acoplamento | testar |

## Gate do sensor

O sensor principal deve ser selecionado antes do layout porque alternativas podem não ser pin-compatible e podem exigir firmware, alimentação e filtros diferentes.

A auditoria deve registrar:

- fabricante e part number exato;
- datasheet e revisão;
- encapsulamento e footprint;
- tensão e interface;
- faixa, taxa e ruído relevantes;
- código LCSC;
- classificação basic/extended;
- estoque e data/hora;
- custo por quantidade;
- risco de substituição;
- biblioteca/driver testados.

## Estratégia de redução de risco

1. provar o pipeline com módulo de desenvolvimento;
2. consultar biblioteca de montagem antes do esquemático final;
3. preferir passivos basic parts;
4. evitar BGA e dupla face sem necessidade;
5. reservar pontos de teste e opção de rework;
6. não tratar componente alternativo como drop-in sem revisão elétrica e de firmware.
