# Technical Architecture

Status: `historical_v1_on_hold`

> Arquitetura do monitor de condição V1. Preservada como histórico e bloqueada até que a V2 selecione outro conceito e produza sua própria arquitetura.

## Blocos históricos

```text
USB-C 5 V -> proteção/regulação -> ESP32-S3
                                  |-> sensor de vibração via SPI
                                  |-> LED e botão
                                  |-> USB CDC para captura e debug
                                  |-> Wi-Fi -> MQTT -> dashboard
                                  |-> conector de expansão
```

## Estados do dispositivo

- `boot`: autoteste em andamento;
- `ready`: aquisição válida, sem decisão ainda;
- `nominal`: escore abaixo do limiar com qualidade válida;
- `inspect`: escore acima do limiar e persistência satisfeita;
- `degraded`: sensor, modelo, armazenamento ou rede com falha recuperável;
- `fault`: aquisição ou integridade inválida; sem inferência promovida.

O estado `inspect` é recomendação de inspeção, não diagnóstico.

## Pipeline do sinal

1. adquirir amostras com contador monotônico;
2. detectar perda, saturação e janela incompleta;
3. remover offset somente com transformação versionada;
4. extrair atributos no domínio do tempo e frequência;
5. executar baseline;
6. executar TinyML se modelo e features forem compatíveis;
7. aplicar limiar, persistência e histerese;
8. emitir payload e indicação local.

## Payload MQTT mínimo

```json
{
  "schema": "condition-monitor/v1",
  "device_id": "public-alias",
  "timestamp": "ISO-8601",
  "state": "nominal",
  "quality": "valid",
  "anomaly_score": 0.0,
  "threshold": 0.0,
  "features_version": "features-v1",
  "model_version": "model-v1",
  "firmware_version": "firmware-v1"
}
```

Valores acima são estrutura, não dados medidos.

## Persistência e privacidade

- Nenhuma credencial entra em firmware versionado.
- O identificador público não deve revelar MAC, pessoa ou localização.
- Dados brutos permanecem locais por padrão.
- Telemetria contém features e estado, salvo modo explícito de captura.
- Logs de erro não exibem senha ou token.

## Compatibilidade de modelo

O firmware só carrega um modelo se `features_version`, forma de entrada, quantização e checksum forem compatíveis. Incompatibilidade leva a `degraded` e mantém o baseline quando seguro.

## Operação offline

Perda de Wi-Fi ou broker não interrompe aquisição, baseline, inferência nem indicação local. Mensagens podem ser descartadas ou armazenadas em fila limitada; a política será congelada depois do orçamento de memória.

## Decisões pendentes

- sensor principal e taxa de amostragem;
- tamanho e sobreposição de janela;
- baseline escolhido;
- arquitetura TinyML;
- política de fila offline;
- autenticação MQTT;
- dashboard local ou remoto.
