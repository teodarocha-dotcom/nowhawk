# NowHawk

**[nowhawk.com](https://nowhawk.com)**: toda segunda, às 6h45, os 3 fatos da semana que mexem com os negócios no Brasil e 1 sinal de cada setor que o leitor escolher. NowHawk. Saiba e decida.

## O que há no site

- [Morning Brief](https://nowhawk.com/morning-brief/), a edição da semana, e [os setores](https://nowhawk.com/setores/).
- [Selic, dólar e IPCA](https://nowhawk.com/indicadores/), [o que o mercado espera](https://nowhawk.com/expectativas/), [Boletim Focus](https://nowhawk.com/boletim-focus/), [IPCA mês a mês](https://nowhawk.com/ipca/) e [Copom](https://nowhawk.com/copom/).
- [Calendário econômico](https://nowhawk.com/calendario-economico/) e [reforma tributária em 2027](https://nowhawk.com/reforma-tributaria-2027/).
- [Artigos](https://nowhawk.com/artigos/) e [vídeos](https://nowhawk.com/videos/).
- [Nossos padrões](https://nowhawk.com/metodo/) e [correções](https://nowhawk.com/correcoes/).

O texto é próprio, com a fonte de cada linha, e nenhuma edição sai sem a aprovação de uma pessoa.

## Fontes e dados

Os robôs do site leem só dados oficiais: Banco Central do Brasil (Selic, dólar, Copom e Boletim Focus) e IBGE (IPCA e calendário de divulgações). Os dados do Boletim Focus têm a licença [ODbL](https://opendatacommons.org/licenses/odbl/1-0/). Nenhum robô lê site de notícia.

É informação e análise, não recomendação de investimento.

## Como funciona

- `engine/numeros.py` e `engine/historico.py` leem o Banco Central e o IBGE e gravam em `data/`.
- `engine/monta.py` escreve o site inteiro numa pasta; `engine/indexnow.py` avisa os buscadores.
- `data/edicoes/` guarda as edições do Morning Brief. `engine/edicoes.py` confere as regras e o selo de aprovação: se o texto muda depois de aprovado, o selo quebra e a edição não vai para o site nem para o e-mail.
- `engine/envio.py` manda a edição da segunda (`.github/workflows/brief.yml`). A pasta `api/` é o cadastro.
- `.github/workflows/site.yml` monta e publica o site algumas vezes por dia no GitHub Pages.

## Direitos

O código, os textos, o nome NowHawk e a marca são da NeuroplianceLAB, com todos os direitos reservados. Para citar: "NowHawk (nowhawk.com)", com o link da página.
