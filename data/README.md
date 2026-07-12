# Data

Status: `empty_by_design`

## Política

- dados brutos grandes ficam fora do Git e entram por release, storage ou Git LFS decidido posteriormente;
- manifests, schemas, hashes, splits e amostras pequenas podem ser versionados;
- nenhuma credencial, MAC, SSID, localização ou dado pessoal;
- cada sessão registra condição, montagem, velocidade/carga, dispositivo, sensor, versões e timestamps;
- exclusões preservam motivo e contagem;
- treino e teste nunca compartilham a mesma sessão física.

## Estrutura prevista

- `raw/`: captura imutável, ignorada pelo Git;
- `manifests/`: inventário e SHA-256;
- `processed/`: dados derivados reproduzíveis;
- `splits/`: atribuição por sessão;
- `samples/`: subconjunto pequeno para testes.

## Licença

A licença do dataset será definida antes da publicação, considerando propriedade dos sinais, direitos do autor e termos da parceria.
