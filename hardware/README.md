# Hardware

Status: `historical_v1_on_hold`

> O objetivo abaixo pertence ao monitor de condição V1. O hardware da V2 permanece indefinido até `CONCEPT-SELECTED`.

## Objetivo histórico da revisão A

Placa vibration-first com ESP32-S3, sensor triaxial, USB-C, proteção, indicação local, botão, pontos de teste e interface de expansão.

## Saídas obrigatórias

- fonte EDA e bibliotecas customizadas;
- PDF do esquemático;
- imagens 2D/3D da PCB;
- relatório ERC/DRC/DFM;
- Gerber e furação;
- BOM com fabricante e LCSC;
- CPL/Pick-and-Place;
- desenho de montagem;
- hash e revisão do pacote.

## Pastas previstas

- `eda/`: fonte do esquemático e layout;
- `fabrication/`: pacotes versionados por revisão;
- `assembly/`: desenho, BOM, CPL e inspeção;
- `reviews/`: checklists e achados.

Nenhum arquivo de fabricação deve ser criado como placeholder. O primeiro pacote só entra após `FABRICATION-READY`.
