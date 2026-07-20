# Rascunho de resposta à JLCPCB (V2)

Status: `concept_discovery_v2`

> Rascunho com dois finalistas selecionados (MakerCam e Sketchbot), pedido de apoio audiovisual reformulado e perguntas de negociação restauradas. Substitui o V1 (`RESPONSE_DRAFT.md`) quando pronto para envio.

Assunto: Proposta de projeto com PCB, movimento e IA para colaboração com a JLCPCB

---

Boa tarde, Lua,

Perdão pela demora em responder. Estive ocupado com as obrigações de fim de semestre, mas aproveitei para avançar na seleção do conceito e organizar a proposta.

Sobre a produção audiovisual: a câmera do meu celular quebrou e preciso de um equipamento adequado para bancada e close-ups. Estou avaliando um iPhone 15 Pro ou 16 pela qualidade de gravação e portabilidade. Gostaria de saber se há possibilidade de apoio financeiro para essa aquisição, ou alternativamente, um kit de produção (câmera de ação, microfone, iluminação e tripé/suporte), verba adicional, reembolso previamente aprovado ou locação. Posso apresentar orçamento para aprovação antes de qualquer contratação.

## Projetos finalistas

Dos seis conceitos que investiguei, selecionei dois finalistas que melhor combinam movimento físico filmável, integração natural com os serviços da JLCPCB e potencial de conteúdo:

1. **MakerCam Motion Rig**: rig motorizado de câmera para gravações de bancada e maker. É o conceito com melhor equilíbrio entre movimento, utilidade imediata e necessidade real de produção audiovisual. Usa PCB customizada para controle de motores, firmware reproduzível e peças 3D para trilhos e suportes.

2. **Condition Monitor Vibration-First**: nó aberto de monitoramento de condição para pequenos motores, ventiladores e bancadas mecatrônicas de baixa tensão. A placa usa ESP32-S3 e sensoriamento triaxial de vibração para extrair indicadores do sinal, executar detecção de anomalias localmente e publicar o estado por IoT em um dashboard. Usa PCB customizada, firmware reproduzível e peças 3D para gabinete e fixture de sensor.

Ambos incluem baseline funcional sem IA e uma função de IA justificável (reconhecimento de cena no MakerCam, detecção de anomalias por TinyML no Condition Monitor). Vou executar uma prova de conceito de baixo custo com peças que já tenho para confirmar viabilidade antes de fechar o escopo.

## Conteúdos previstos

- **Vídeo principal** mostrando o caminho completo: problema, esquemático, PCB, fabricação, firmware, IA, teste, limites e reprodução, com a parceria aparecendo naturalmente no primeiro terço;
- **Vídeo curto de demonstração** para reels/shorts;
- **Artigo técnico passo a passo** com esquemático, BOM, Gerber, firmware e protocolo de teste;
- **Repositório público no GitHub** com release versionada e guia de reprodução;
- **Publicação secundária** em LinkedIn ou fórum técnico.

Cronograma previsto: aproximadamente 30 dias após o recebimento integral dos itens apoiados, com envio para revisão de vocês até o 25º dia. Hashtags `#JLCPCB` e `#JLCPCBProjetos`, marcação da conta oficial e link/cupom personalizado conforme vocês fornecerem.

## O que a JLCPCB recebe

- Conteúdo audiovisual mostrando o processo real de encomenda, fabricação e montagem com os serviços de vocês;
- Narrativa técnica autêntica, do esquemático ao hardware funcionando, que comunica valor da JLCPCB para uma audiência maker, estudantil e profissional;
- Repositório aberto e reproduzível que serve de referência para outros projetos usarem os serviços da JLCPCB;
- Transparência total: falhas, limites e revisões serão mostrados, o que reforça credibilidade da marca e do projeto;
- Revisão prévia de marca e informações comerciais antes da publicação.

## Pontos para confirmar

Para fechar um escopo realista, poderiam confirmar:

1. Qual teto e formato de apoio estariam disponíveis para PCB, PCBA, componentes, impressão 3D, frete e tributos?
2. Quantas placas montadas fariam sentido e se há cobertura para uma revisão de fabricação, caso necessária?
3. O apoio audiovisual pode contemplar aquisição de equipamento, envio, empréstimo, reembolso, verba adicional ou locação? Como ficam propriedade, frete, tributos e eventual devolução?
4. Há remuneração de produção além de créditos, produtos e apoio audiovisual?
5. Quais entregáveis e qual rede social seriam obrigatórios?
6. Como funcionam os direitos de repostagem, uso de imagem, impulsionamento e eventual exclusividade?
7. A revisão prévia se limita a marca e informações comerciais, preservando a publicação transparente de testes, falhas e limites técnicos?
8. O prazo começa no recebimento integral de todos os itens apoiados, incluindo equipamento audiovisual quando aplicável?

Se o conceito fizer sentido, preparo em seguida um escopo de uma página, arquitetura preliminar e orçamento estimado para aprovação antes de iniciar o layout.

Um abraço,

Carlos Icaro Paiva
