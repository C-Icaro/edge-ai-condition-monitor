# Safety Plan

Status: `active_discovery_guardrails`

## Classificação

Qualquer finalista será um protótipo experimental de bancada, de baixa tensão, sem certificação e sem função de segurança. Limites específicos serão definidos após `CONCEPT-SELECTED`.

## Limites elétricos

- eletrônica lógica preferencialmente alimentada por USB-C ou fonte DC protegida;
- atuadores limitados a 24 V DC no MVP;
- fonte com limitação de corrente, fusível/proteção e cabos dimensionados;
- nenhuma conexão direta à rede elétrica;
- separar alimentação de lógica e potência quando corrente/transientes exigirem;
- desenergizar antes de alterar fiação, mecanismo, payload, ferramenta ou sensor.

## Limites mecânicos

- mapear esmagamento, pinçamento, rotação, projeção e colisão de cada mecanismo;
- fixar base, motores, cabos, ferramenta e payload;
- usar guarda ou distância segura onde houver parte rápida, pesada ou exposta;
- manter face, cabelo, roupa e ferramentas fora do envelope de movimento;
- iniciar com velocidade, aceleração, torque e curso mínimos;
- definir limites físicos e de software antes de movimento autônomo;
- prever parada acessível e estado seguro após falha de sensor, rede ou controlador.

## Pré-ensaio

- [ ] fonte desligada;
- [ ] cabos e polaridade conferidos;
- [ ] base, atuadores, ferramenta, payload e guarda firmes;
- [ ] envelope de movimento livre;
- [ ] limites físicos e de software configurados;
- [ ] parada acessível e testada em baixa energia;
- [ ] corrente, velocidade, aceleração, torque e curso limitados;
- [ ] câmera e observadores fora da zona de risco;
- [ ] configuração e sessão registradas.

## Stop conditions

Parar se houver colisão, travamento, movimento inesperado, deslocamento, afrouxamento, aquecimento, odor, ruído abrupto, corrente anormal, contato com guarda, cabo no envelope de movimento ou perda de supervisão.

## Conteúdo

Vídeo não deve incentivar reprodução sem mostrar guarda, baixa tensão e limites. Cenas de risco não podem ser usadas apenas por impacto visual.

## Responsabilidade

Nenhuma automação, detecção ou resposta de IA do protótipo substitui supervisão, limites físicos, análise de segurança ou operação profissional.
