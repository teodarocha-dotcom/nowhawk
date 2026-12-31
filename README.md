# Código do site nowhawk.com

O site está em **[nowhawk.com](https://nowhawk.com)**. Este repositório guarda só o código e os dados oficiais que ele usa.

- `engine/numeros.py` e `engine/historico.py` leem o Banco Central e o IBGE e gravam em `data/`.
- `engine/monta.py` escreve o site inteiro numa pasta. `.github/workflows/site.yml` publica.
- `data/edicoes/` guarda as edições aprovadas. `engine/edicoes.py` confere o selo de aprovação.
- `engine/envio.py` manda a edição da segunda. `api/` é o cadastro.

Dados do Boletim Focus sob a licença [ODbL](https://opendatacommons.org/licenses/odbl/1-0/). Código, textos, nome e marca: NeuroplianceLAB, todos os direitos reservados.
