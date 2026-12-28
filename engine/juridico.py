"""Terms of use and privacy, in plain language. Fixed text with the date of the last change."""
import divulgacoes as dv
import pecas
from pages import ENDERECO, SITE

ATUALIZADO = '2026-12-28'
QUEM = f'<b>NeuroplianceLAB</b> (MEI), CNPJ <span style="white-space:nowrap">70.473.856/0001-60</span>, com endereço comercial na {ENDERECO}'


def sec(i, titulo, corpo, ancora=''):
    return f'<section class="sec" aria-labelledby="j{i}"{ancora}><h2 id="j{i}">{titulo}</h2>\n{corpo}</section>\n'


def ul(*xs):
    return '<ul class="chg">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'


TERMOS = [
    ('Quem presta o serviço', f'<p>O NowHawk é um produto da {QUEM}.</p>\n<p>Para falar com a gente, escreva para <b>contato@nowhawk.com</b>.</p>'),
    ('O que você encontra aqui', '<p>O Morning Brief, um e-mail semanal, e um site com números oficiais do Brasil, calendário econômico, a reforma tributária por setor, artigos e vídeos. Tudo é gratuito, e o site não pede cadastro. Nada está à venda.</p>'),
    ('O Morning Brief', ul(
        'Sai às segundas, perto das 6h45 (horário de Brasília). Se uma edição não for aprovada a tempo, ela atrasa ou não sai naquela semana.',
        'Traz 3 sinais gerais e 1 sinal de cada setor escolhido. Se um setor não tiver um bom sinal na semana, o bloco dele não sai.',
        'Só recebe quem confirma o e-mail. Para trocar de setor ou parar, use o link no fim de qualquer edição.',
        'O serviço pode mudar ou acabar. Se isso acontecer, avisamos por e-mail.')),
    ('Como usar o conteúdo', ul(
        'Você pode citar trechos e números do NowHawk, com crédito e link.',
        'Para reproduzir um texto ou um vídeo inteiro, peça autorização pelo e-mail acima.',
        f'Os dados oficiais pertencem às fontes e seguem as regras delas. Os do Boletim Focus têm a licença <a href="{pecas.ODBL}" rel="license noopener">ODbL</a>.',
        'O <a href="/seu-site/">quadro com Selic, dólar e IPCA</a> pode ir para o seu site, de graça.')),
    ('Não é recomendação', '<p>O NowHawk é informação e análise. Ele não recomenda comprar, vender ou manter nenhum investimento e não substitui contador, advogado ou outro profissional habilitado. As decisões que você tomar a partir dele são suas.</p>'),
    ('Erros e correções', '<p>Erros podem acontecer. Confira a fonte antes de decidir. Se achar um erro, veja a página de <a href="/correcoes/">correções</a>.</p>'),
    ('Links para outros sites', '<p>Cada linha leva à sua fonte. Os outros sites têm regras próprias, e não respondemos pelo conteúdo deles.</p>'),
    ('Seus dados', '<p>A <a href="/privacidade/">página de privacidade</a> explica o que recebemos, para que usamos e como pedir para apagar.</p>'),
    ('Mudanças nestes termos', '<p>Estes termos podem mudar. A versão que vale está sempre nesta página, com a data da atualização no fim.</p>'),
    ('Lei aplicável', '<p>Valem as leis do Brasil, inclusive o Código de Defesa do Consumidor. Você pode buscar os seus direitos no foro da cidade onde mora.</p>'),
]

PRIVACIDADE = [
    ('Quem cuida dos seus dados', f'<p>O NowHawk é um produto da {QUEM}. É ela que responde pelos dados descritos aqui.</p>\n<p>Para qualquer pedido sobre os seus dados, escreva para <b>contato@nowhawk.com</b>.</p>', ''),
    ('O que recebemos', '<p>O único cadastro do site é o do Morning Brief. Guardamos só isto:</p>' + ul(
        '<b>Mensagens:</b> o seu e-mail, o seu nome e o que você escrever para contato@nowhawk.com.',
        '<b>Cadastro no Morning Brief:</b> o e-mail, os setores escolhidos, a data da confirmação e se cada e-mail foi entregue, aberto ou clicado. Para evitar abusos, guardamos também um código feito a partir do e-mail, que não permite lê-lo, com a hora do último pedido.',
        '<b>Lista de espera e pedidos de teste para empresas, encerrados em dezembro de 2026:</b> os dados enviados no formulário, como e-mail, nome, empresa, setor e a origem da visita.',
        '<b>Pagamentos do NowHawk Empresas, se houve contratação:</b> nome, e-mail, plano e se o pagamento foi feito. Nunca vemos o número do cartão.'), ''),
    ('Para que usamos', ul(
        'Responder à sua mensagem.',
        'Enviar o Morning Brief, com os setores que você escolheu, só para quem confirmou o e-mail.',
        'Cumprir obrigações legais, no caso dos registros de pagamento.')
     + '<p>No Morning Brief e na lista de espera, a base é o seu consentimento, que você pode retirar quando quiser. Nas mensagens e nos pedidos de teste, é responder ao que você pediu. Não vendemos nem alugamos os seus dados. O site não usa cookies de anúncios.</p>', ''),
    ('Com quem os dados ficam', ul(
        '<b>ImprovMX</b>, que encaminha as mensagens enviadas para contato@nowhawk.com até a nossa caixa de e-mail.',
        '<b>Google</b>, pelo Gmail, onde recebemos essas mensagens.',
        '<b>Resend</b>, que guarda a lista do Morning Brief e envia os e-mails.',
        '<b>Netlify</b>, onde roda o cadastro do Morning Brief e a página das suas escolhas.',
        '<b>FormSubmit</b>, que recebeu os formulários da lista de espera e dos pedidos de teste, encerrados em dezembro de 2026.',
        '<b>Asaas</b>, instituição de pagamento, no caso de quem contratou o NowHawk Empresas.',
        '<b>GitHub</b>, que hospeda o site e, como qualquer servidor, pode registrar o endereço IP de quem visita, por segurança.',
        '<b>Umami</b>, que conta as visitas ao site sem cookies. Recebe a página aberta e de onde você veio, sem identificar você.')
     + '<p>Esses serviços guardam dados fora do Brasil, principalmente nos Estados Unidos e na União Europeia, só para o que está escrito ao lado de cada um e pelo prazo descrito nesta página. Não compartilhamos seus dados com mais ninguém, a não ser por obrigação legal.</p>', ''),
    ('Cookies', '<p>O site não usa cookies, nem próprios nem de anúncios. Se isso mudar, esta página muda antes, e você decide se aceita.</p>'
     '<p>O navegador guarda apenas o idioma que você escolheu, no seu próprio aparelho. Se você abrir <a href="/#nao-contar">nowhawk.com/#nao-contar</a>, ele guarda também um lembrete para não contar as suas visitas. Nada disso sai do seu aparelho.</p>', ' id="cookies"'),
    ('Contagem de visitas', '<p>Para saber quantas pessoas visitam o site e de onde elas chegam, usamos o Umami, um contador que não usa cookies e não guarda nada no seu aparelho. Ele registra a página aberta, o site de onde você veio, o país, o idioma, o tipo de aparelho e o navegador. Esses dados não identificam você, não são cruzados com outros sites e ficam em servidores na União Europeia.</p>', ' id="visitas"'),
    ('Como sair da lista do Morning Brief', '<p>Toda edição tem, no fim, o link <b>Trocar de setor ou parar de receber</b>. O botão de cancelar inscrição do seu programa de e-mail também funciona. Se preferir, escreva para contato@nowhawk.com.</p>', ' id="brief"'),
    ('Por quanto tempo', '<p>O cadastro no Morning Brief fica guardado até você sair. Se você sair, guardamos o e-mail só para não mandar de novo sem você pedir. Registros de pagamento ficam pelo tempo que a lei exige. Os demais, enquanto a conversa com você fizer sentido. Você pode pedir a exclusão a qualquer momento, respeitados esses prazos legais.</p>', ''),
    ('Seus direitos', '<p>Você pode pedir para confirmar se temos dados seus, ver, corrigir ou apagar esses dados, retirar o consentimento e saber com quem eles foram compartilhados. Basta escrever para o e-mail acima, que é o nosso canal para assuntos de dados pessoais. Respondemos em até 15 dias. Se a resposta não resolver, você pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD).</p>', ''),
]


def grava(out_dir, icon_tag, rel, nome, title, desc, lead, corpo):
    url = SITE + rel + '/'
    trail = [('Início', SITE), (nome, url)]
    html = (f'{dv.crumbs(trail)}\n<h1>{nome}.</h1>\n<p class="lead">{lead}</p>\n{corpo}'
            f'<p class="note" style="margin:40px 0 0">Atualizado em {pecas.day_short(dv.date.fromisoformat(ATUALIZADO))}.</p>\n')
    pecas.write(out_dir, rel, dv.page(title, desc, url, dv.about_ld(url, title, desc, trail, ATUALIZADO, 'WebPage'), icon_tag, html, caixa=False))
    return url


def build(out_dir, icon_tag):
    a = grava(out_dir, icon_tag, 'termos', 'Termos de uso', 'Termos de uso | NowHawk',
              'As regras para usar o site do NowHawk: o que é gratuito, como citar o conteúdo e o que ele é e não é.',
              'As regras para usar o site do NowHawk, em linguagem simples.', ''.join(sec(i, t, c) for i, (t, c) in enumerate(TERMOS, 1)))
    b = grava(out_dir, icon_tag, 'privacidade', 'Privacidade', 'Privacidade | NowHawk',
              'O que o NowHawk recebe de você, para que usa, com quem ficam os dados e como pedir para ver ou apagar tudo.',
              'O que o NowHawk recebe de você, para que usa, com quem ficam os dados e como pedir para ver ou apagar tudo. Em linguagem simples, conforme a Lei Geral de Proteção de Dados (LGPD).',
              ''.join(sec(i, t, c, x) for i, (t, c, x) in enumerate(PRIVACIDADE, 1)))
    return [a, b]
