# Concept Exploration V2 - Movimento e impacto visual

Status: `user_ranking_pending`

Data: 2026-07-12

## Por que a seleção foi reaberta

Feedback do usuário:

> “A ideia que você escolheu não me agrada muito. Gostaria de investigar outras opções.”

Na calibração seguinte, o usuário selecionou três direções:

- robótica e mecanismos;
- ferramenta maker/laboratório;
- experiência criativa.

O motivo específico de rejeição foi **pouco movimento ou impacto visual**. Tema industrial, dataset de IA e utilidade pessoal não foram marcados como problemas.

## Correção do método

A matriz V1 subponderou entusiasmo autoral e presença física. A V2 inclui movimento/impacto visual como maior peso. Pontuações continuam sendo hipóteses de priorização, não pesquisa de mercado nem escolha final.

| critério | peso |
| --- | ---: |
| vontade autoral + movimento/impacto visual | 25 |
| aderência ao perfil público | 15 |
| demonstração natural de PCB/PCBA/3D | 15 |
| viabilidade em aproximadamente um mês após recebimento | 15 |
| clareza e força da demonstração em vídeo | 10 |
| utilidade ou continuidade depois da parceria | 10 |
| papel natural da IA, sem uso ornamental | 5 |
| reprodutibilidade aberta | 5 |
| **total** | **100** |

## Opção A - MakerCam Motion Rig

**Operador robótico de câmera para bancada maker.**

- Problema: gravar sozinho montagem, solda, testes e movimentos de protótipos com enquadramento repetível.
- MVP: controlador ESP32-S3, eixo linear + pan, drivers silenciosos, fim de curso, USB-C, presets, timelapse e interface web.
- Mecânica: carriage, cabeça pan e suportes impressos em 3D; perfil/trilho comercial para reduzir risco.
- IA: rastreamento de objeto/mãos como extensão após o movimento programado funcionar; baseline sem IA permanece útil.
- Gancho visual: o equipamento movimenta a câmera que registra o próprio processo de fabricação.
- Prova barata: um eixo, um motor, um driver e suporte de celular/câmera antes da PCB.
- Principal risco: suavidade, ruído e capacidade de carga. Redução: congelar MVP em slide + pan, sem tilt motorizado.
- Evidência de plausibilidade: `SRC-20260712-009` e `SRC-20260712-014`.

## Opção B - Sketchbot Generative Drawing Robot

**Robô SCARA de mesa que transforma SVGs e composições assistidas por IA em desenho físico.**

- Problema: converter criação digital em arte física reproduzível e filmável.
- MVP: ESP32-S3, três servos, braços impressos, caneta, homing, web app e execução de caminhos vetoriais.
- IA: geração ou estilização de SVG fora do loop crítico; firmware recebe vetor validado. Padrões offline mantêm o produto funcional.
- Gancho visual: time-lapse do traço surgindo e comparação entre prompt, vetor e objeto físico.
- Prova barata: braços em papelão/acrílico, três servos e desenho de formas simples.
- Principal risco: folga, calibração e cinemática. Redução: área pequena, velocidade baixa e caneta com compensação.
- Evidência de plausibilidade: `SRC-20260712-011`.

## Opção C - Moti Expressive Desk Robot

**Robô expressivo estacionário com olhos, pescoço e resposta a presença/som.**

- Problema: tornar interação com sistemas embarcados mais legível, emocional e educativa.
- MVP: cabeça de mesa, pescoço de dois graus de liberdade, olhos em displays, microfone, sensor de presença/distância, áudio e web control.
- IA: classificação pequena de gestos/sons ou wake word; comportamentos determinísticos são baseline obrigatório.
- Gancho visual: expressões, orientação para o usuário e personalidade imediatamente perceptíveis.
- Prova barata: um servo, um display e três estados expressivos antes da carcaça final.
- Principal risco: escopo crescer para robô móvel/assistente geral. Redução: sem rodas, braços ou LLM obrigatório na revisão A.
- Evidência de plausibilidade: `SRC-20260712-010` e `SRC-20260712-014`.

## Opção D - ServoLab Motion Bench

**Ferramenta automática para caracterizar servos de projetos robóticos.**

- Problema: servos são instalados sem medir limites, corrente, velocidade, repetibilidade ou comportamento sob carga.
- MVP: controle manual/sweep/center, corrente, posição de referência, fixture impressa, exportação de curva e relatório por servo.
- Extensão: carga medida e detecção de curva anômala após baseline determinístico.
- Gancho visual: servo em movimento, gráficos sincronizados e comparação lado a lado.
- Prova barata: sweep + corrente em um servo comercial.
- Principal risco: medição de torque elevar custo e segurança. Redução: corrente/posição no MVP; carga como extensão.
- Evidência de plausibilidade: `SRC-20260712-013`.

## Opção E - Inspectron PCB Stage

**Palco motorizado de inspeção de PCB com iluminação e visão assistida.**

- Problema: inspeção manual de montagem e documentação tem enquadramento inconsistente e pode omitir polaridade, presença ou legibilidade.
- MVP: turntable ou eixo XY pequeno, iluminação controlada, câmera, captura por posições e comparação com imagem de referência.
- IA: QR/component recognition do ESP-WHO ou modelo externo depois de uma baseline de alinhamento/diferença de imagem.
- Gancho visual: varredura automática e marcação de regiões para revisão humana.
- Prova barata: turntable de um eixo, ring light e captura repetível.
- Principal risco: óptica/dataset consumirem o prazo. Redução: revisão A faz aquisição e comparação assistida, não “inspeção automática perfeita”.
- Evidência de plausibilidade: `SRC-20260712-014`.

## Opção F - Kinetic Light Creature

**Escultura robótica com pétalas/dedos, luz e coreografia reativa.**

- Problema/oportunidade: explorar movimento coordenado como interface e objeto artístico aberto.
- MVP: três a cinco elementos articulados, servos ou steppers, LEDs, sensor de proximidade/som e coreografias locais.
- IA: classificador pequeno de gesto/som seleciona coreografia; sequência determinística permanece baseline.
- Gancho visual: maior impacto plástico e melhores thumbnails da lista.
- Prova barata: um módulo articulado repetível antes de multiplicar mecanismos.
- Principal risco: custo, quantidade de peças e segurança mecânica. Redução: três módulos na revisão A; expansão apenas se a unidade passar.
- Evidência de plausibilidade e alerta de custo: `SRC-20260712-012`.

## Matriz V2

Notas de 1 a 5. Total = `soma(peso × nota / 5)`.

| opção | vontade/movimento | perfil | JLCPCB | prazo | vídeo | continuidade | IA | aberto | total / 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A. MakerCam Motion Rig | 5 | 5 | 5 | 4 | 5 | 5 | 4 | 5 | **96** |
| B. Sketchbot | 5 | 5 | 4 | 4 | 5 | 4 | 4 | 5 | **91** |
| C. Moti Desk Robot | 5 | 5 | 5 | 3 | 5 | 3 | 5 | 4 | **89** |
| D. ServoLab | 4 | 5 | 4 | 5 | 4 | 5 | 3 | 5 | **88** |
| E. Inspectron | 4 | 5 | 5 | 3 | 4 | 5 | 5 | 4 | **86** |
| F. Kinetic Light Creature | 5 | 4 | 5 | 3 | 5 | 2 | 4 | 4 | **83** |

## Leitura executiva

- **MakerCam** equilibra melhor movimento, utilidade imediata e a necessidade real de produção audiovisual.
- **Sketchbot** oferece a demonstração física mais clara com complexidade mecânica controlável.
- **Moti** tem maior potencial de personalidade e assinatura autoral, mas exige disciplina severa de escopo.
- **ServoLab** é o fallback mais seguro e útil se os conceitos mais expressivos falharem na prova barata.
- **Inspectron** conecta-se fortemente à JLCPCB, mas visão/óptica podem dominar o mês.
- **Kinetic Light Creature** maximiza impacto visual, porém tem menor utilidade recorrente e maior risco mecânico.

## Prova antes da escolha final

Para os dois conceitos favoritos do usuário:

1. criar storyboard de 30 segundos;
2. estimar BOM, serviços e peças impressas;
3. montar prova de um único movimento com peças disponíveis;
4. testar se o efeito visual aparece em câmera comum;
5. listar o que continua útil sem IA;
6. decidir `select`, `iterate` ou `reject`.

## Próximo gate

O usuário deve escolher **duas opções finalistas**. Nenhuma opção desta V2 está selecionada enquanto esse ranking não for registrado.
