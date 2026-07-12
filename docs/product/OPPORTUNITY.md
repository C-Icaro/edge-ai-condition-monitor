# Opportunity

Status: `historical_v1_on_hold`

> Documento preservado como hipótese da V1. Não representa a oportunidade atual enquanto a seleção V2 estiver aberta.

## Problema

Pequenas bancadas de robótica, makerspaces e laboratórios didáticos conseguem medir vibração com módulos baratos, mas normalmente não têm um caminho reproduzível entre sinal, mudança de condição, inferência local, alerta IoT e evidência de teste.

## Trabalho a realizar

Quando um motor ou ventilador de baixa tensão mudar de comportamento, o operador quer receber um sinal de inspeção compreensível, para decidir se interrompe o experimento e investiga, sem depender de enviar continuamente dados brutos para a nuvem.

## Oportunidade de parceria

O projeto demonstra em uma única narrativa:

- projeto e fabricação de PCB;
- montagem de componentes SMD;
- integração ESP32 e sensores;
- Edge AI com limites auditáveis;
- conectividade IoT e interface de decisão;
- gabinete e fixture impressos em 3D;
- documentação aberta e reprodutível.

## Hipótese

Se um nó vibration-first aprender ou caracterizar o comportamento nominal de uma bancada e comparar novas janelas localmente, então mudanças controladas de condição poderão gerar um alerta útil e explicável, com menor tráfego e sem exigir conexão para inferência.

## Sinais observáveis

A hipótese ganha suporte se:

- sessões nominais independentes gerarem distribuição estável de features;
- anomalias controladas forem separáveis no holdout;
- o baseline e o TinyML superarem o limiar de aceite definido antes do teste;
- o alerta permanecer disponível sem Wi-Fi;
- outro usuário reproduzir montagem, firmware e protocolo a partir do release.

A hipótese é enfraquecida se:

- pequenas remontagens dominarem a diferença entre condições;
- o modelo só funcionar em janelas do mesmo ensaio usado no treino;
- a taxa necessária exceder a capacidade do sensor/MCU escolhidos;
- falsos alertas tornarem a decisão inutilizável;
- o escopo de fabricação ultrapassar prazo e apoio disponíveis.

## Não objetivos

- prever a data de falha;
- identificar automaticamente a causa física;
- substituir inspeção humana;
- proteger uma máquina;
- certificar equipamento;
- competir com instrumentação industrial calibrada.

## Decisão de continuidade

Avançar para PCB somente se a prova com módulos de desenvolvimento demonstrar aquisição repetível, processamento no orçamento do ESP32-S3 e separação inicial entre nominal e pelo menos uma anomalia controlada sem vazamento de sessão.
