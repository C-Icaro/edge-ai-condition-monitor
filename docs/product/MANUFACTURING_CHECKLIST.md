# Manufacturing Checklist

Status: `not_started`

## Fonte

- [ ] EDA e versão registradas.
- [ ] Esquemático e layout no repositório.
- [ ] Bibliotecas customizadas versionadas.
- [ ] Revisão da placa presente em cobre/silkscreen.

## BOM

- [ ] Part number de fabricante exato.
- [ ] Código LCSC exato.
- [ ] Estoque e data registrados.
- [ ] Basic/extended identificado.
- [ ] Quantidade e designators reconciliados.
- [ ] DNI/DNP explicitamente excluídos da montagem.
- [ ] Alternativas revisadas, sem substituição silenciosa.

## PCB

- [ ] ERC revisado.
- [ ] DRC revisado.
- [ ] Regras compatíveis com capacidade escolhida.
- [ ] Keepout de antena respeitado.
- [ ] USB, sensor e desacoplamento revisados conforme datasheets.
- [ ] Pontos de teste acessíveis.
- [ ] Fiduciais e tooling avaliados.
- [ ] Polaridade legível.
- [ ] Fixação compatível com gabinete/fixture.

## Exportação

- [ ] Gerber visualizado em ferramenta independente.
- [ ] Arquivos de furação presentes.
- [ ] Contorno único e dimensões corretas.
- [ ] BOM no formato aceito.
- [ ] CPL com origem, unidade, lado e rotação conferidos.
- [ ] Preview de montagem comparado ao layout.
- [ ] DFM executado e achados resolvidos ou aceitos.

## Release

- [ ] `hardware_revision` congelada.
- [ ] pacote nomeado sem sobrescrever revisão anterior.
- [ ] SHA-256 registrado.
- [ ] revisão por segunda pessoa ou checklist independente.
- [ ] custo e apoio aprovados antes do pedido.
- [ ] licença de hardware decidida em `DEC-20260712-005`.

## Recebimento

- [ ] embalagem e quantidade registradas;
- [ ] inspeção visual e dimensional;
- [ ] curto entre rails verificado antes de energizar;
- [ ] primeira energização com limite de corrente;
- [ ] consumo, rails, boot, USB e sensor registrados;
- [ ] não conformidades separadas entre design, montagem e fabricação.
