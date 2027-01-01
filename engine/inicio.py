"""The home page in Portuguese, English and Spanish, written from the same official numbers as the inner pages.

Every number is already in the page when it is published: no script fetches anything. The only script keeps the clocks
of the map, the chosen language and the phone menu. Standard library only.
"""
import base64
import hashlib
import json
import os
from datetime import date, datetime, timedelta

import artigos
import divulgacoes as dv
import edicoes
import pecas
import reforma
import semanal
import videos
from pages import ENDERECO_LD, SITE, esc
from pecas import BRT, MESES, MESES_EN, ODBL

MODELO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelo')
MESES_ES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
parte = lambda nome: open(os.path.join(MODELO, nome), encoding='utf-8').read().strip()

# releases of the calendar, by the first words of the Portuguese name
NOMES = {
    'en': [('IPCA-15', 'IPCA-15, mid-month inflation'), ('IPCA', 'IPCA, official inflation'), ('PNAD', 'Unemployment rate'), ('PIB', 'GDP'),
           ('Produção', 'Industrial production'), ('Vendas', 'Retail sales'), ('Volume', 'Services volume'), ('Boletim Focus', 'Focus survey'),
           ('Copom: decisão', 'Copom: interest rate decision'), ('Ata', 'Copom minutes')],
    'es': [('IPCA-15', 'IPCA-15, inflación de mitad de mes'), ('IPCA', 'IPCA, la inflación oficial'), ('PNAD', 'Tasa de desempleo'), ('PIB', 'PIB'),
           ('Produção', 'Producción industrial'), ('Vendas', 'Ventas minoristas'), ('Volume', 'Volumen de servicios'), ('Boletim Focus', 'Encuesta Focus'),
           ('Copom: decisão', 'Copom: decisión de tasas'), ('Ata', 'Acta del Copom')],
}

T = {
 'pt': {
  'title': 'NowHawk Intelligence: briefing executivo semanal grátis',
  'desc': 'Briefing executivo grátis, por e-mail, toda segunda, às 6h45: 3 fatos da semana e 1 sinal de cada setor que você escolher, com peso de 1 a 5 e a fonte.',
  'busca': ('Página do NowHawk com o Morning Brief semanal gratuito, os sinais por setor, os números oficiais do Brasil (Selic, dólar, IPCA e o Boletim Focus), a reforma '
            'tributária por setor, artigos e vídeos. Serifa editorial sobre azul-cobalto, tinta e osso, com um mapa-múndi em linha.'),
  'h1': 'Quem vê do alto<br><span style="margin-left:0.027em">fica por cima.</span>', 'k': 5.097, 'l': -0.040, 'slogan': 'Saiba e decida.', 'ks': 4.634,
  'p': '<strong>Briefing executivo por e-mail, toda segunda, às 6h45:</strong> os 3 fatos da semana que mexem com o seu negócio e 1 sinal de cada setor que você escolher. De graça, com o peso de 1 a 5 e a fonte.',
  'cta': ('#receber', 'Receber de graça'), 'cta2': ('/morning-brief/', 'Conhecer o Morning Brief'),
  'mapa': 'Mapa-múndi com a hora local em Singapura, São Paulo, Bruxelas, Riad, Xangai e Washington',
  'card': 'Números de hoje', 'selic': 'Selic', 'aa': 'ao ano', 'usd': 'Dólar', 'usd2': 'Dólar comercial', 'dia': 'no dia', 'ipca': 'IPCA em 12 meses', 'ate': 'até',
  'prox': 'Próxima data:', 'fontes': 'Fontes: Banco Central do Brasil e IBGE.',
  'num': 'Os números de hoje.', 'num_p': 'Selic, dólar e inflação, o que o mercado espera e as próximas divulgações oficiais.',
  'c1': ('Agora', 'Banco Central e IBGE', '/indicadores/', 'Os números em detalhe'),
  'sim': ('Quanto {y} custa ao seu negócio?', 'Digite uma compra em dólar, uma dívida ou um contrato. A conta sai com a projeção do mercado e com o erro que ela costuma ter.', '/simulador/', 'Fazer a conta'),
  'c2': ('O que o mercado espera', 'Boletim Focus de {d}', '/expectativas/', 'Todas as projeções do mercado'),
  'c3': ('Próximas datas', 'IBGE e Banco Central', '/calendario-economico/', 'O calendário de 2027'),
  'f': ('Selic no fim de {y}', 'Inflação (IPCA) em {y}', 'Dólar no fim de {y}', 'Crescimento do PIB em {y}'), 'med': 'mediana de {n} projeções',
  'nota': ('Atualizado em {t} (horário de Brasília). Fontes: Banco Central do Brasil e IBGE. Contém dados do Boletim Focus, disponíveis sob a licença {o}.'),
  'ref': 'Reforma tributária, setor por setor.',
  'ref_p': 'A cobrança da CBS e do IBS começa em 1º de março de 2027. O plenário do STF ainda vai julgar a data. Veja o que muda no seu setor, com o artigo da lei.',
  'ref_n': [('01/03', 'começa a cobrança'), ('10,4%', 'alíquota-padrão da CBS em 2027'), ('0,1%', 'alíquota do IBS em 2027')],
  'ref_a': ('/reforma-tributaria-2027/', 'Ver o que muda em 2027'), 'ref_v': 'Em vídeo: O PIS e a Cofins vão acabar (4:01)',
  'met': 'Cada linha mostra a fonte.', 'met_p': 'Quatro regras valem para tudo o que está aqui.',
  'met_l': [('Fonte primeiro', 'Banco Central, IBGE, leis e Diário Oficial. Impostos com o artigo da lei ao lado.'),
            ('Texto nosso', 'Contamos os fatos com as nossas palavras, com crédito e link. Não copiamos notícia.'),
            ('Uma pessoa aprova', 'Cada edição, artigo e vídeo passa por uma pessoa antes de ir ao ar.'),
            ('Sem palpite', 'Não recomendamos comprar ou vender ativos e não tomamos lado político.')],
  'met_a': [('/metodo/', 'Nossos padrões'), ('/correcoes/', 'Correções'), ('/quem-faz/', 'Quem faz')],
  'faq': 'Perguntas.',
  'faq_l': [('O que é o NowHawk?', 'Um briefing executivo semanal, entregue como newsletter gratuita, para quem decide em empresas no Brasil. Toda segunda, às 6h45, o Morning Brief leva ao seu e-mail os 3 fatos da semana e 1 sinal de cada setor que você escolher. O site traz também os números do dia, a reforma tributária por setor, artigos e vídeos.'),
            ('De onde vêm os fatos do Morning Brief?', 'De fontes oficiais, como o Banco Central, o IBGE, as leis e o Diário Oficial. Quando um fato só existe na imprensa, dizemos o nome do veículo e deixamos o link. O texto é sempre nosso.'),
            ('De onde vêm os números?', 'A Selic, o dólar e as projeções do Boletim Focus vêm do Banco Central do Brasil. O IPCA e as datas de divulgação vêm do IBGE. Cada número mostra a data a que se refere.'),
            ('Quais setores posso escolher?', 'Agronegócio, energia e clima, serviços financeiros, indústria e logística, setor público e varejo e consumo. Pode marcar quantos quiser, ou nenhum, e trocar quando quiser.'),
            ('O NowHawk usa inteligência artificial?', 'Usa, como apoio para pesquisar e escrever. Cada edição, artigo e vídeo é aprovado por uma pessoa antes de ir ao ar. As páginas de números são montadas por programa, direto da fonte oficial.'),
            ('O NowHawk recomenda investimentos?', 'Não. O site é informação e análise. Não recomenda comprar, vender ou manter nenhum ativo.'),
            ('Posso usar os números no meu site?', 'Pode, com crédito. Há também um quadro grátis com Selic, dólar e IPCA, que se atualiza sozinho.'),
            ('Achei um erro. O que eu faço?', 'Escreva para contato@nowhawk.com com o endereço da página. A gente confere na fonte, corrige e registra na página de correções.')],
  'end_p': 'O fato vem com o peso e a fonte. A decisão fica com você.', 'and': ' e ',
 },
 'en': {
  'title': "NowHawk Intelligence: Brazil's key numbers and dates",
  'desc': "Brazil's interest rate, dollar and inflation today, what the market expects and the dates ahead. Each number with its official source.",
  'busca': ("NowHawk page with Brazil's official numbers in English (Selic rate, dollar, IPCA inflation and the Focus survey) and the next release dates of IBGE and the central "
            'bank. Editorial serif over cobalt blue, ink and bone, with a line-drawn world map.'),
  'h1': 'See from above.<br><span style="margin-left:0.000em">Stay on top.</span>', 'k': 4.969, 'l': -0.041, 'slogan': 'Know, then decide.', 'ks': 5.986,
  'p': "<strong>Brazil's key numbers and the dates ahead.</strong> Straight from the source, each with its date.",
  'cta': ('/en/brazil-interest-rate/', 'See the interest rate'), 'cta2': ('/en/brazil-economic-calendar/', 'See the calendar'),
  'mapa': 'World map with the local time in Singapore, São Paulo, Brussels, Riyadh, Shanghai and Washington',
  'card': "Today's numbers", 'selic': 'Selic rate', 'aa': 'a year', 'usd': 'Dollar', 'usd2': 'Dollar, commercial rate', 'dia': 'on the day', 'ipca': 'Inflation, 12 months', 'ate': 'to',
  'prox': 'Next date:', 'fontes': 'Sources: Banco Central do Brasil and IBGE.',
  'num': 'What comes next.', 'num_p': 'What the market expects for interest rates, inflation and the dollar, and the next official releases.',
  'c2': ('What the market expects', 'Focus survey, {d}', '/en/brazil-economic-forecast/', 'All the market forecasts'),
  'c3': ('Dates ahead', 'IBGE and Banco Central do Brasil', '/en/brazil-economic-calendar/', 'The 2027 calendar'),
  'f': ('Selic rate, end of {y}', 'Inflation (IPCA) in {y}', 'Dollar, end of {y}', 'GDP growth in {y}'), 'med': 'median of {n} forecasts',
  'nota': 'Updated on {t} (Brasília time). Sources: Banco Central do Brasil and IBGE. Contains data from the Focus survey, made available under the {o}.',
  'ref': 'Tax reform, sector by sector.',
  'ref_p': "Brazil's new consumption taxes, CBS and IBS, start to be collected on 1 March 2027. The full Supreme Court still has to rule on the date. Our page, in Portuguese, shows what changes in each sector.",
  'ref_n': [('1 March', 'collection starts'), ('10.4%', 'standard CBS rate in 2027'), ('0.1%', 'IBS rate in 2027')],
  'ref_a': ('/reforma-tributaria-2027/', 'See what changes (in Portuguese)'), 'ref_v': '',
  'met': 'Every line shows its source.', 'met_p': 'Four rules hold for everything here.',
  'met_l': [('Source first', 'Numbers from the central bank and IBGE. Taxes with the article of the law beside them.'),
            ('Our own words', 'We tell the facts in our own words, with credit and a link. We do not copy news.'),
            ('A person approves', 'Articles and videos are approved by a person before they are published.'),
            ('No tips', 'We do not recommend buying or selling assets, and we take no political side.')],
  'met_a': [('/metodo/', 'Our standards (in Portuguese)'), ('/correcoes/', 'Corrections (in Portuguese)')],
  'faq': 'Questions.',
  'faq_l': [('What is NowHawk?', 'A free website for people who make decisions in companies in Brazil. It brings together the official numbers of the day, the dates ahead, the tax reform by sector, articles and videos, with the source of every line. Most pages are in Portuguese.'),
            ('Where do the numbers come from?', 'The Selic rate, the dollar and the Focus survey forecasts come from the Banco Central do Brasil. Inflation (IPCA) and the release dates come from IBGE. Each number shows the date it refers to.'),
            ('What is the Morning Brief?', 'A free weekly e-mail in Portuguese, every Monday at 6:45 in Brasília: three facts of the week for business in Brazil and one signal for each sector the reader chooses. NowHawk writes it from official sources, and a person approves each edition.'),
            ('Does NowHawk use artificial intelligence?', 'Yes, to help with research and writing. Articles and videos are approved by a person before they are published. The number pages are built by a program, straight from the official source.'),
            ('Does NowHawk give investment advice?', 'No. The site is information and analysis. It does not recommend buying, selling or holding any asset.'),
            ('I found a mistake. What do I do?', 'Write to contato@nowhawk.com with the address of the page. We check it at the source, correct it and record it on the corrections page.')],
  'end_p': "Every number comes with its source. The decision stays with you.", 'and': ' and ',
  'mais': 'In English.', 'mais_l': [('/en/brazil-interest-rate/', 'Interest rate and Copom', 'The Selic rate in force, every meeting and what the market expects.'),
                                    ('/en/brazil-inflation-rate/', 'Inflation rate', 'The IPCA month by month, by year and in 12 months.'),
                                    ('/en/brazil-economic-forecast/', 'Market forecast', 'The dollar, interest rate, inflation and GDP, year by year.'),
                                    ('/en/brazil-economic-calendar/', 'Economic calendar', 'The confirmed release dates of 2027.')],
 },
 'es': {
  'title': 'NowHawk Intelligence: cifras y fechas clave de Brasil',
  'desc': 'La tasa Selic, el dólar y la inflación de Brasil hoy, lo que espera el mercado y las próximas fechas. Cada cifra con su fuente oficial.',
  'busca': ('Página del NowHawk en español con las cifras oficiales de Brasil (Selic, dólar, IPCA y la encuesta Focus) y las próximas fechas del IBGE y del Banco Central. '
            'Serifa editorial sobre azul cobalto, tinta y hueso, con un mapamundi en línea.'),
  'h1': 'Más altura,<br><span style="margin-left:-0.001em">más ventaja.</span>', 'k': 3.983, 'l': -0.014, 'slogan': '', 'ks': 0,
  'p': '<strong>Las cifras, las fechas y las reglas de Brasil que pesan en tu negocio.</strong> Directo de la fuente, con la fecha de cada una.',
  'cta': ('/indicadores/', 'Ver las cifras de hoy'), 'cta2': ('/calendario-economico/', 'Ver el calendario'),
  'mapa': 'Mapamundi con la hora local en Singapur, São Paulo, Bruselas, Riad, Shanghái y Washington',
  'card': 'Cifras de hoy', 'selic': 'Selic', 'aa': 'al año', 'usd': 'Dólar', 'usd2': 'Dólar comercial', 'dia': 'en el día', 'ipca': 'Inflación en 12 meses', 'ate': 'hasta',
  'prox': 'Próxima fecha:', 'fontes': 'Fuentes: Banco Central do Brasil e IBGE.',
  'num': 'Lo que viene.', 'num_p': 'Lo que espera el mercado para la tasa de interés, la inflación y el dólar, y las próximas publicaciones oficiales.',
  'c2': ('Lo que espera el mercado', 'Encuesta Focus del {d}', '/expectativas/', 'Todas las proyecciones'),
  'c3': ('Próximas fechas', 'IBGE y Banco Central do Brasil', '/calendario-economico/', 'El calendario de 2027'),
  'f': ('Selic a fines de {y}', 'Inflación (IPCA) en {y}', 'Dólar a fines de {y}', 'Crecimiento del PIB en {y}'), 'med': 'mediana de {n} proyecciones',
  'nota': 'Actualizado el {t} (hora de Brasilia). Fuentes: Banco Central do Brasil e IBGE. Contiene datos de la encuesta Focus, disponibles bajo la licencia {o}. Las páginas internas están en portugués.',
  'ref': 'Reforma tributaria, sector por sector.',
  'ref_p': 'Los nuevos impuestos al consumo de Brasil, CBS e IBS, empiezan a cobrarse el 1 de marzo de 2027. El pleno del Supremo aún debe juzgar la fecha. La página, en portugués, muestra qué cambia en cada sector.',
  'ref_n': [('1/3', 'empieza el cobro'), ('10,4%', 'tasa estándar de la CBS en 2027'), ('0,1%', 'tasa del IBS en 2027')],
  'ref_a': ('/reforma-tributaria-2027/', 'Ver qué cambia (en portugués)'), 'ref_v': '',
  'met': 'Cada línea muestra su fuente.', 'met_p': 'Cuatro reglas valen para todo lo que está aquí.',
  'met_l': [('La fuente primero', 'Cifras del Banco Central y del IBGE. Impuestos con el artículo de la ley al lado.'),
            ('Texto propio', 'Contamos los hechos con nuestras palabras, con crédito y enlace. No copiamos noticias.'),
            ('Una persona aprueba', 'Artículos y videos pasan por una persona antes de publicarse.'),
            ('Sin consejos', 'No recomendamos comprar ni vender activos y no tomamos partido político.')],
  'met_a': [('/metodo/', 'Nuestros criterios (en portugués)'), ('/correcoes/', 'Correcciones (en portugués)')],
  'faq': 'Preguntas.',
  'faq_l': [('¿Qué es el NowHawk?', 'Un sitio gratuito para quienes deciden en empresas en Brasil. Reúne las cifras oficiales del día, las próximas fechas, la reforma tributaria por sector, artículos y videos, con la fuente de cada línea. La mayoría de las páginas está en portugués.'),
            ('¿De dónde vienen las cifras?', 'La Selic, el dólar y las proyecciones de la encuesta Focus vienen del Banco Central do Brasil. La inflación (IPCA) y las fechas de publicación vienen del IBGE. Cada cifra muestra su fecha.'),
            ('¿Qué es el Morning Brief?', 'Un correo semanal gratuito, en portugués, cada lunes a las 6:45 (hora de Brasilia): tres hechos de la semana para los negocios en Brasil y una señal de cada sector que el lector elige. NowHawk lo escribe a partir de fuentes oficiales y una persona aprueba cada edición.'),
            ('¿El NowHawk usa inteligencia artificial?', 'Sí, como apoyo para investigar y escribir. Una persona aprueba los artículos y los videos antes de publicarlos. Las páginas de cifras las arma un programa, directo de la fuente oficial.'),
            ('¿El NowHawk recomienda inversiones?', 'No. El sitio es información y análisis. No recomienda comprar, vender ni mantener ningún activo.'),
            ('Encontré un error. ¿Qué hago?', 'Escribe a contato@nowhawk.com con la dirección de la página. Lo verificamos en la fuente, lo corregimos y lo registramos en la página de correcciones.')],
  'end_p': 'Cada cifra viene con su fuente. La decisión queda en tus manos.', 'and': ' y ',
 },
}

SCRIPT = """
{
const F = {}, L = document.documentElement.lang;
const tick = () => { const d = new Date(); document.querySelectorAll('[data-tz]').forEach(e => { const z = e.dataset.tz; F[z] = F[z] || new Intl.DateTimeFormat(L, { hour: '2-digit', minute: '2-digit', timeZone: z }); e.textContent = F[z].format(d); }); };
tick(); setInterval(tick, 20000);
document.querySelectorAll('a[data-lang]').forEach(a => a.addEventListener('click', () => { try { localStorage.setItem('nh-lang', a.dataset.lang); } catch (e) {} }));
const ds = document.querySelectorAll('.nav details');
document.addEventListener('click', e => ds.forEach(d => { if (d.open && (!d.contains(e.target) || e.target.closest('a'))) d.open = false; }));
document.addEventListener('keydown', e => { if (e.key === 'Escape') ds.forEach(d => { if (d.open) { d.open = false; d.querySelector('summary').focus(); } }); });
}
"""
MOLDURA = "if(window.top!==window.self&&/(^|\\.)nowhawk\\.com$/.test(location.hostname)){document.documentElement.style.display=\"none\";try{window.top.location.replace(location.href)}catch(e){}}"
LINGUA = "try{var g=localStorage.getItem('nh-lang');if(g==='en'||g==='es')location.replace('/'+g+'/'+location.search+location.hash)}catch(e){}"


# ---------------------------------------------------------------- numbers and dates
def n(v, p, lang):
    s = f'{v:,.{p}f}'
    return s if lang == 'en' else s.replace(',', 'X').replace('.', ',').replace('X', '.')


def dm(d, lang):
    return f'{d.day} {MESES_EN[d.month - 1][:3]}' if lang == 'en' else f'{d.day:02d}/{d.month:02d}'


def por_extenso(d, lang):
    if lang == 'en':
        return f'{d.day} {MESES_EN[d.month - 1]}'
    return f'{d.day} de {(MESES if lang == "pt" else MESES_ES)[d.month - 1]}'


def convite(t, data):
    """The way into the simulator, under the numbers of the day."""
    ys = (data.get('expectativas') or {}).get('years') or []
    if not t.get('sim') or not ys:
        return ''
    a, p, u, b = t['sim']
    return (f'<aside class="sm" aria-labelledby="sm-t"><h3 id="sm-t">{esc(a.format(y=ys[0]))}</h3><div><p>{esc(p)}</p><a class="btn btn-co" href="{u}">{esc(b)}</a></div></aside>\n')


def linha(nome, valor, nota):
    return f'<div><span>{esc(nome)}</span><b>{esc(valor)}</b><small>{esc(nota)}</small></div>'


def hoje(ind, t, lang):
    out = []
    ddmm = lambda s: datetime.strptime(s, '%d/%m/%Y').date()
    s, d, i = ind.get('selic'), ind.get('dolar'), ind.get('ipca12')
    if s:
        out.append((t['selic'], n(s['value'], 2, lang) + '%', f'{t["aa"]}, {dm(ddmm(s["date"]), lang)}'))
    if d:
        v = ''
        if d.get('prev'):
            c = (d['value'] / d['prev'] - 1) * 100
            v = f'{"+" if c >= 0 else "-"}{n(abs(c), 2, lang)}% {t["dia"]}, '
        out.append((t['usd2'], 'R$ ' + n(d['value'], 4, lang), v + dm(ddmm(d['date']), lang)))
    if i:
        m = ddmm(i['date'])
        mes = {'pt': MESES, 'en': MESES_EN, 'es': MESES_ES}[lang][m.month - 1]
        out.append((t['ipca'], n(i['value'], 2, lang) + '%', f'{t["ate"]} {mes}' + (f' {m.year}' if lang == 'en' else f' de {m.year}')))
    return out


def mercado(ex, t, lang):
    y = (ex.get('years') or [None])[0]
    out = []
    for k, nome, brl in zip(('Selic', 'IPCA', 'Câmbio', 'PIB Total'), t['f'], (0, 0, 1, 0)):
        c = ((ex.get('anuais') or {}).get(k) or {}).get(y) or {}
        if c.get('m') is not None:
            out.append((nome.format(y=y), ('R$ ' if brl else '') + n(c['m'], 2, lang) + ('' if brl else '%'), t['med'].format(n=c.get('n'))))
    return out


def datas(today, lang, quantas=4):
    """The next official releases, from tomorrow on."""
    out = []
    for d, _, nome, fonte, _u in dv.agenda_events(today + timedelta(days=1), today + timedelta(days=45)):
        nome = nome.split(' (refer')[0]
        if nome.startswith('Copom: primeiro'):
            continue
        if lang == 'pt':
            nome = 'Boletim Focus' if nome.startswith('Boletim Focus') else nome.split(': os motivos')[0]
        else:
            nome = next((b for a, b in NOMES[lang] if nome.startswith(a)), nome)
        out.append((nome, dm(d, lang), 'IBGE' if fonte == 'IBGE' else ('Banco Central' if lang == 'pt' else 'Banco Central do Brasil')))
    vistos, res = set(), []
    for x in out:  # the weekly Focus shows once
        if x[0] not in vistos:
            vistos.add(x[0])
            res.append(x)
    return res[:quantas]


# ---------------------------------------------------------------- page
def falcao(w, cor='#FFFFFF', cls='mk'):
    return (f'<svg class="{cls}" width="{w}" height="{w * .4326:.1f}" viewBox="0 0 1000 432.6" aria-hidden="true"><use href="#nh-hawk" fill="{cor}"></use>'
            f'<use href="#nh-eye" fill="{cor}"></use><use href="#nh-eye" fill="#FF5B3A"></use></svg>')


def bloco_videos():
    itens = videos.NO_YOUTUBE + [{'title': v['title'], 'href': f'/videos/{v["slug"]}/', 'img': v['img'], 'dur': v['dur']} for v in videos.VIDEOS if v['yt'] == '4ohFBhQprVE']
    out = ''
    for i, v in enumerate(itens[:3]):
        ext = ' target="_blank" rel="noopener"' if v['href'].startswith('http') else ''
        out += (f'<a class="v{i + 1}" href="{v["href"]}"{ext}><span class="vi">{pecas.quadro_de_video(v["img"], "(max-width:700px) 92vw, " + ("760px" if i == 0 else "430px"))}</span>'
                f'<h3>{esc(v["title"])}</h3><small>{v["dur"]}</small></a>')
    return (f'<section class="vids" aria-labelledby="vids-t"><div class="w"><div class="hd"><h2 class="big" id="vids-t">Vídeos.</h2>'
            f'<a class="lnk" href="/videos/">Ver todos os vídeos</a></div><div class="vg">{out}</div></div></section>')


def cartao_edicao(e):
    """First screen: the three signals of the week."""
    itens = ''.join(f'<li><a href="/morning-brief/{e["data"]}/#s{i}"><small><i class="{semanal.classe(s["peso"])}" aria-hidden="true"></i>{esc(s["tema"])}, peso {s["peso"]} de 5</small>{semanal.m(s["titulo"])}</a></li>'
                    for i, s in enumerate(e['gerais'], 1))
    return (f'<div class="hh"><h2 id="hoje-t">{falcao(32.4, "#0A0F24")}Morning Brief</h2><span>{edicoes.extenso(semanal.dia(e), False)}</span></div>'
            f'<ol class="ed">{itens}</ol><p class="px"><a href="/morning-brief/{e["data"]}/">{"Ler a edição da semana" if edicoes.da_semana(e) else "Ler a última edição"}</a></p>')


def receber():
    return ('<section class="rec" id="receber" aria-labelledby="rec-t"><span id="teste"></span><div class="w"><div><h2 class="big" id="rec-t">Escolha os seus setores.</h2>'
            f'<p class="lead">Os 3 sinais gerais vêm sempre. A próxima edição sai na segunda, {edicoes.extenso(edicoes.proxima(), False)}.</p></div>{semanal.cadastro(i="h")}</div></section>\n')


def por_setor(e):
    itens = ''.join(f'<a href="/setores/{s}/"><small>{esc(n)}</small><h3>{semanal.m(e["setores"][s]["titulo"])}</h3></a>' for s, n, _ in edicoes.SETORES if s in e['setores'])
    return ('<section class="pse" aria-labelledby="pse-t"><div class="w"><div class="hd"><h2 class="big" id="pse-t">' + ('Nesta semana' if edicoes.da_semana(e) else 'Na última edição') + ', por setor.</h2>'
            f'<a class="lnk" href="/setores/">Ver todos os setores</a></div><div class="pg">{itens}</div></div></section>\n')


def monta(data, lang, now):
    t, X = T[lang], pecas.TXT[lang]
    url = SITE + X['home'].lstrip('/')
    ind, ex = data.get('indicadores') or {}, data.get('expectativas') or {}
    up = datetime.fromisoformat(data['updated'].replace('Z', '+00:00')).astimezone(BRT)
    h_, m_, d_ = hoje(ind, t, lang), mercado(ex, t, lang), datas(now.date(), lang)
    recs = dv.focus_files()
    pub = date.fromisoformat(recs[-1]['publicado']) if recs else now.date()
    pub_t = f'{pub.day} {MESES_EN[pub.month - 1]} {pub.year}' if lang == 'en' else pub.strftime('%d/%m/%Y')
    quando = f'{up.day} {MESES_EN[up.month - 1]} {up.year}, {up:%H:%M}' if lang == 'en' else f'{up:%d/%m/%Y}, {up:%H:%M}'
    odbl = f'<a href="{ODBL}" rel="license noopener">{"Open Database License" if lang == "en" else "ODbL"}</a>'
    dol = ind.get('dolar') or {}
    card = [(a, b, c) for a, b, c in h_]
    if dol and len(card) > 1:
        card[1] = (t['usd'], 'R$ ' + n(dol['value'], 2, lang), h_[1][2])
    cols = ''
    grupos = ([(t['c1'], h_)] if t.get('c1') else []) + [(t['c2'], m_), (t['c3'], d_)]
    for (tit, sub, href, ler), rows in grupos:
        cols += (f'<div class="nc"><h3>{esc(tit)}</h3><p>{esc(sub.format(d=pub_t))}</p><div class="nl">{"".join(linha(*r) for r in rows)}</div>'
                 f'<a class="lnk" href="{href}">{esc(ler)}</a></div>')
    setores = ''.join(f'<li><a href="/reforma-tributaria-2027/#{s}">{esc(nome)}</a></li>' for s, nome, _ in reforma.SETORES) if lang == 'pt' else ''
    prox = d_[0] if d_ else None
    eds = edicoes.no_ar(now.date()) if lang == 'pt' else []
    cartao = cartao_edicao(eds[0]) if eds else ''
    if not cartao:
        cartao = (f'<div class="hh"><h2 id="hoje-t">{falcao(32.4, "#0A0F24")}{esc(t["card"])}</h2><span>{por_extenso(up.date(), lang)}</span></div>'
                  f'<div class="nl">{"".join(linha(*r) for r in card)}</div>'
                  + (f'<p class="px"><b>{esc(t["prox"])}</b> {esc(prox[1])}, {esc(prox[0])} ({esc(prox[2])}).</p>' if prox else '')
                  + f'<p class="fo">{esc(t["fontes"])}</p>')
    faq_ld = {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': X['lang'], 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq_l']]}
    org = dict(pecas.ORG, logo=SITE + 'assets/logo.png', image=f'{SITE}assets/{pecas.OG[lang]}', alternateName=['NowHawk Intelligence', 'Now Hawk'],
               slogan='NowHawk. Saiba e decida.', description=t['desc'], address=ENDERECO_LD, areaServed={'@type': 'Country', 'name': 'Brasil'})
    ld = {'@context': 'https://schema.org', '@graph': [
        org,
        {'@type': 'WebSite', '@id': SITE + '#website', 'url': SITE, 'name': 'NowHawk', 'alternateName': ['Now Hawk', 'nowhawk.com'], 'inLanguage': ['pt-BR', 'en', 'es'],
         'publisher': {'@id': SITE + '#org'}, 'creator': {'@type': 'Organization', 'name': 'NeuroplianceLAB'}},
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': t['title'], 'description': t['desc'], 'inLanguage': X['lang'],
         'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': SITE + '#org'}, 'primaryImageOfPage': f'{SITE}assets/{pecas.OG[lang]}', 'dateModified': data['updated']},
        faq_ld]}
    scripts = [MOLDURA] + ([LINGUA] if lang == 'pt' else []) + [SCRIPT]
    sha = ' '.join("'sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() + "'" for s in scripts)
    csp = (f"default-src 'self'; script-src 'self' {sha} https://cloud.umami.is; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; "
           f"connect-src 'self' https://gateway.umami.is{' ' + semanal.API if lang == 'pt' else ''}; form-action 'self'; base-uri 'self'; object-src 'none'; frame-src 'none'; manifest-src 'self'; upgrade-insecure-requests")
    alts = ''.join(f'<link rel="alternate" hreflang="{hl}" href="{SITE}{u.lstrip("/")}">\n' for u, hl, _, _ in pecas.LINGUAS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}">'
    og = f'{SITE}assets/{pecas.OG[lang]}'
    mapa = parte('mapa.svg').replace('%MAPA%', esc(t['mapa']))
    if lang != 'pt':
        for a, b in {'en': (('Singapura', 'Singapore'), ('Bruxelas', 'Brussels'), ('Riad', 'Riyadh'), ('Xangai', 'Shanghai')),
                     'es': (('Singapura', 'Singapur'), ('Bruxelas', 'Bruselas'), ('Xangai', 'Shanghái'))}[lang]:
            mapa = mapa.replace(f'>{a}<', f'>{b}<')
    mais = ''
    if t.get('mais'):
        mais = (f'<section class="mais" aria-labelledby="mais-t"><div class="w"><h2 class="big" id="mais-t">{t["mais"]}</h2><div class="mg">'
                + ''.join(f'<a href="{u}"><h3>{esc(a)}</h3><p>{esc(b)}</p></a>' for u, a, b in t['mais_l']) + '</div></div></section>')
    arts = ''
    if lang == 'pt':
        arts = ('<section class="arts" id="artigos" aria-labelledby="arts-t"><div class="w"><div><h2 class="big" id="arts-t">Artigos.</h2>'
                '<p class="lead">Decisão, informação e economia, com a fonte de cada número.</p><a class="lnk" href="/artigos/">Ver todos os artigos</a></div>'
                f'<div class="ar-l">{artigos.home_block()}</div></div></section>')
    ref_v = f'<a class="lnk" href="https://youtu.be/zANiR9cs8QI" target="_blank" rel="noopener">{esc(t["ref_v"])}</a>' if t['ref_v'] else ''
    return f'''<!DOCTYPE html>
<html lang="{X['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<script>{MOLDURA}</script>
<title>{esc(t['title'])}</title>
<meta name="claude:search" content="{esc(t['busca'])}">
<meta name="description" content="{esc(t['desc'])}">
<link rel="canonical" href="{url}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="NowHawk">
<meta property="og:locale" content="{X['locale']}">
<meta property="og:title" content="{esc(t['title'])}">
<meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#1534C9">
<link rel="apple-touch-icon" href="{SITE}assets/apple-touch-icon.png">
{parte('icone.html')}
{f'<script>{LINGUA}</script>' if lang == 'pt' else ''}
<link rel="preload" href="/assets/fonts/instrument-serif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-sans-var.woff2" as="font" type="font/woff2" crossorigin>
<style>
{parte('inicio.css')}{pecas.MOLDURA_CSS}{semanal.CSS_CAD if lang == 'pt' else ''}
</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>
<script src="/assets/medir.js" defer></script>
{'<script src="/assets/cadastro.js" defer></script>' if lang == 'pt' else ''}
<script defer src="https://cloud.umami.is/script.js" data-website-id="e9d4a90c-9717-4183-8d10-47822b18810d" data-domains="nowhawk.com,www.nowhawk.com" data-exclude-hash="true"></script>
</head>
<body>
{parte('desenhos.svg')}
{pecas.topo(lang, '', falcao(50.9))}
<main id="top">
<section class="hero" aria-labelledby="hero-t"><div class="w">
<div class="hero-top">
<div class="hero-head" style="--k:{t['k']};--l:{t['l']}em"><div class="flyby" aria-hidden="true"><span class="fb-line"></span>{falcao(60, '#fff', 'fb-hawk')}</div>
<h1 id="hero-t">{t['h1']}</h1></div>
<div class="hero-copy"><p>{t['p']}</p>
<div class="hero-cta"><a class="btn btn-w" href="{t['cta'][0]}">{esc(t['cta'][1])}</a><a class="lnk" href="{t['cta2'][0]}">{esc(t['cta2'][1])}</a></div></div>
</div>
<div class="mapwrap">
{mapa}
<aside class="hoje" aria-labelledby="hoje-t">
{cartao}
</aside>
</div>
</div></section>
{receber() if lang == 'pt' else ''}{por_setor(eds[0]) if eds and eds[0].get('setores') else ''}<section class="num{' tres' if t.get('c1') else ''}" id="numeros" aria-labelledby="num-t"><div class="w">
<div class="hd"><h2 class="big" id="num-t">{t['num']}</h2><p class="lead">{esc(t['num_p'])}</p></div>
<div class="ng">{cols}</div>
<p class="nota">{t['nota'].format(t=quando, o=odbl)}</p>
{convite(t, data)}</div></section>
<section class="ref" id="reforma" aria-labelledby="ref-t"><div class="w">
<div class="hd"><h2 class="big" id="ref-t">{t['ref']}</h2><p class="lead">{esc(t['ref_p'])}</p></div>
<dl class="rn">{''.join(f'<div><dt>{esc(b)}</dt><dd>{esc(a)}</dd></div>' for a, b in t['ref_n'])}</dl>
{f'<ul class="rs">{setores}</ul>' if setores else ''}
<div class="ra"><a class="btn btn-w" href="{t['ref_a'][0]}">{esc(t['ref_a'][1])}</a>{ref_v}</div>
</div></section>
{arts}{bloco_videos() if lang == 'pt' else mais}
<section class="met" aria-labelledby="met-t"><div class="w">
<div><h2 class="big" id="met-t">{t['met']}</h2><p class="lead">{esc(t['met_p'])}</p><p class="ma">{''.join(f'<a class="lnk" href="{u}">{esc(a)}</a>' for u, a in t['met_a'])}</p></div>
<ul>{''.join(f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in t['met_l'])}</ul>
</div></section>
<section class="faq" aria-labelledby="faq-t"><div class="w">
<h2 class="big" id="faq-t">{t['faq']}</h2>
<div>{''.join(f'<details><summary>{esc(q)}<i aria-hidden="true">+</i></summary><p>{esc(a)}</p></details>' for q, a in t['faq_l'])}</div>
</div></section>
<section class="end" style="--k:{t['ks'] or 4.725}"><div class="w">{falcao(221.9)}<h2 id="end-t"><b>NowHawk{'.' if t['slogan'] else ''}</b><span>{(t['slogan'] or 'Intelligence').replace(' ', '&nbsp;')}</span></h2><p>{esc(t['end_p'])}</p>
<a class="btn btn-w" href="{t['cta'][0]}">{esc(t['cta'][1])}</a></div></section>
</main>
{pecas.rodape(lang, falcao(41.6))}
<script>{SCRIPT}</script>
</body>
</html>
'''


def build(out_dir, data):
    now = datetime.now(BRT)
    for lang in ('pt', 'en', 'es'):
        pasta = os.path.join(out_dir, '' if lang == 'pt' else lang)
        os.makedirs(pasta, exist_ok=True)
        open(os.path.join(pasta, 'index.html'), 'w', encoding='utf-8').write(monta(data, lang, now))
        print('built', SITE + pecas.TXT[lang]['home'].lstrip('/'))
