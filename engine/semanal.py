"""The pages of the weekly Morning Brief, written from the approved editions in data/edicoes/ (see edicoes.py).

- /morning-brief/: what it is, the sign-up and every edition; /morning-brief/AAAA-MM-DD/: one edition, with all sectors.
- /setores/ and /setores/<slug>/: the signals of each sector, its next dates and what the tax reform changes in it.
- /morning-brief/confirmar/ and /morning-brief/preferencias/: opened from the link in the e-mail.
Also gives the home page its three blocks. Standard library only.
"""
import re
import json
import os
from datetime import date, datetime, timedelta

import divulgacoes as dv
import edicoes
import pecas
import reforma
from edicoes import NOME, SETORES, extenso
from pages import SITE, esc

API = 'https://nowhawk-api.netlify.app'
URL = SITE + 'morning-brief/'
HORA = '6h45'
# releases that matter most to each sector, by the first words of their name in the calendar
DATAS = {
    'agro': ('Boletim Focus', 'IPCA', 'PIB', 'Copom: decisão'), 'energia': ('IPCA', 'Produção', 'Copom: decisão', 'PIB'),
    'financas': ('Copom: decisão', 'Ata', 'Boletim Focus', 'IPCA'), 'industria': ('Produção', 'Copom: decisão', 'PIB', 'Boletim Focus'),
    'publico': ('PIB', 'IPCA', 'PNAD', 'Boletim Focus'), 'varejo': ('Vendas', 'IPCA', 'PNAD', 'Copom: decisão'),
}
PERIODICO = {'@type': 'Periodical', '@id': URL + '#periodico', 'name': 'Morning Brief', 'url': URL, 'inLanguage': 'pt-BR', 'isAccessibleForFree': True,
             'description': 'Briefing executivo semanal do NowHawk, entregue como newsletter gratuita, para quem decide em empresas no Brasil. Sai às segundas-feiras.'}
AVISO = 'Informação e análise, não recomendação de investimento.'

CSS_CAD = """
.cad{max-width:640px}.cad form{margin:0}.cad fieldset{border:0;margin:0;padding:0}.cad legend{padding:0;font-weight:600;font-size:17px}
.cad .cx{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 0}
.cad .cx label{position:relative;display:inline-flex;align-items:center;min-height:48px;padding:0 18px;border:1.5px solid #9AA6DC;border-radius:999px;background:#fff;color:var(--ink);font-weight:500;font-size:16px;line-height:1.2;cursor:pointer}
.cad .cx input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
.cad .cx label:hover{border-color:var(--co)}
.cad .cx label:has(input:checked){background:var(--co);border-color:var(--co);color:#fff}
.cad .cx label:has(input:focus-visible){outline:2px solid var(--sig);outline-offset:3px}
.cad .cx i{flex:none;width:0;height:12px;overflow:hidden;transition:width .15s}.cad .cx input:checked~i{width:20px}
.cad .cx i::before{content:"";display:block;width:11px;height:6px;margin-top:1px;border:solid #fff;border-width:0 0 2px 2px;transform:rotate(-45deg);transform-origin:50% 60%}
.cad .em{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;margin:26px 0 0}.cad .em .lb{grid-column:1/-1;font-weight:600;font-size:17px;margin-bottom:2px}.cad .em button{order:1}.cad .em .cad-msg{order:2;grid-column:1/-1}
.cad .em input{width:100%;min-height:54px;padding:0 22px;border:1.5px solid #9AA6DC;border-radius:999px;background:#fff;color:var(--ink);font:400 17px var(--sans)}
.cad .em input::placeholder{color:#5B6072;opacity:1}.cad .em input:focus{border-color:var(--co)}.cad .em input[aria-invalid]{border-color:#B3261E}
.cad button{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 28px;border:0;border-radius:999px;background:var(--co);color:#fff;font:600 16px var(--sans);cursor:pointer}
.cad button:hover{background:var(--co2)}.cad button[disabled]{opacity:.75;cursor:progress}
.cad .cad-msg{margin:2px 0 0;font-weight:500;color:#B3261E}.cad .cad-msg:empty{position:absolute}
.cad .leg{margin:14px 0 0;font-size:14.5px;line-height:1.5;color:var(--mute)}
.cad .cad-ok{outline:none}.cad .cad-ok h2{font:400 34px/1.08 var(--serif);margin:0}.cad .cad-ok p{margin:12px 0 0}
.cad .cad-hp{position:absolute;left:-9999px}.cad .cad-ok{scroll-margin-top:110px}.cad .cad-ok b,.q-e{overflow-wrap:anywhere}
.cad .cad-volta{min-height:44px;padding:0;background:none;color:var(--co);font-weight:500;text-decoration:underline;text-underline-offset:5px}.cad .cad-volta:hover{background:none;color:var(--co2)}
.cad button,.cad .cx label,.btn,.lk{touch-action:manipulation}
[hidden]{display:none!important}
@media(max-width:560px){.cad .em{grid-template-columns:minmax(0,1fr)}.cad .em .cad-msg{order:0;margin:0 0 4px}.cad .cx{gap:8px}.cad .cx label{min-height:46px;padding:0 16px}}
@media(prefers-reduced-motion:reduce){.cad .cx i{transition:none}}
"""
CSS = CSS_CAD + """
.sg{padding:34px 0;border-bottom:1px solid var(--rule)}.sg:first-of-type{padding-top:26px}
.sg .m{display:flex;align-items:center;gap:9px;margin:0;font-size:15px;color:var(--mute)}.sg .m i{flex:none;width:9px;height:9px;border-radius:50%;background:#9AA0B4}.sg .m i.a{background:var(--sig)}.sg .m i.b{background:var(--co)}
.sg h3{font:400 clamp(27px,3.4vw,36px)/1.1 var(--serif);margin:10px 0 0;text-wrap:balance}
.sg p.t{margin:16px 0 0;max-width:55ch}.sg p.t b{font-weight:600}
.sg .f{list-style:none;margin:16px 0 0;padding:0;font-size:15px;color:var(--mute)}.sg .f a{display:inline-block;padding:4px 0;color:var(--co);text-underline-offset:4px}
.sg:has(+.bl){padding-bottom:14px;border-bottom:0}.sg:has(+.go){padding-bottom:0;border-bottom:0}
.bl{margin:56px 0 0;padding:0 0 18px;border-bottom:2px solid var(--ink);font:400 clamp(34px,4.6vw,46px)/1.05 var(--serif)}
.dt{list-style:none;margin:18px 0 0;padding:0}.dt li{display:grid;grid-template-columns:92px minmax(0,1fr);gap:16px;align-items:baseline;padding:13px 0;border-top:1px solid var(--rule)}
.dt b{font:400 25px/1.1 var(--serif);color:var(--co)}
.nn{list-style:none;margin:18px 0 0;padding:0}.nn li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 16px;align-items:center;padding:14px 0;border-top:1px solid var(--rule)}
.nn small{grid-column:1;color:var(--mute);font-size:14px}.nn b{grid-column:2;grid-row:1/3;font:400 32px/1 var(--serif);color:var(--co);white-space:nowrap}
.bl+.nn,.bl+.dt{margin-top:0}.bl+.nn li:first-child,.bl+.dt li:first-child,.bl+.chg li:first-child,.bl+.days li:first-child,.bl+.qa details:first-child{border-top:0}
.go{margin:26px 0 0}.go a{color:var(--co);font-weight:600;text-underline-offset:5px;display:inline-block;padding:10px 0}
.pl{margin:28px 0 0;padding:32px;border-radius:22px;background:#fff}.pl .cad{max-width:none}
.st{list-style:none;margin:34px 0 0;padding:0}.st a{display:block;padding:24px 0;border-top:1px solid var(--rule);text-decoration:none}
.st h2{font:400 32px/1.08 var(--serif);margin:0;color:var(--co)}.st p{margin:8px 0 0;max-width:55ch;color:#3B4056}.st a:hover h2{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px}
.passo{outline:none;min-height:46vh}.passo .btn{margin-top:26px;border:0;cursor:pointer;font:600 17px var(--sans)}.passo .cad{margin-top:28px}.passo .cad button{margin-top:22px}
.lk{display:inline-block;margin:26px 0 0;padding:10px 0;border:0;background:none;color:var(--co);font:500 17px var(--sans);text-decoration:underline;text-underline-offset:5px;cursor:pointer}
.msg{min-height:1.6em;margin:16px 0 0;font-weight:500;color:var(--co)}
@media(max-width:560px){.pl{padding:24px 18px}.dt li{grid-template-columns:70px minmax(0,1fr)}}
"""


def m(s):
    return esc(s).replace('US$ ', 'US$&nbsp;').replace('R$ ', 'R$&nbsp;')


def classe(p):
    return 'a' if p >= 4 else 'b' if p == 3 else ''


def link(n, u):
    fora = '' if u.startswith('/') else ' target="_blank" rel="noopener"'
    return f'<a href="{esc(u)}"{fora}>{m(n)}</a>'


# ---------------------------------------------------------------- the form
def caixas(marcado=()):
    return '<div class="cx">' + ''.join(
        f'<label><input type="checkbox" name="setor" value="{s}"{" checked" if s in marcado else ""}><i aria-hidden="true"></i>{esc(n)}</label>' for s, n, _ in SETORES) + '</div>'


def cadastro(marcado=(), i='c'):
    return (f'<div class="cad"><form data-cadastro novalidate><fieldset><legend>Seus setores, quantos quiser</legend>{caixas(marcado)}</fieldset>'
            f'<div class="em"><label class="lb" for="{i}-em">Seu e-mail</label><input id="{i}-em" type="email" name="email" autocomplete="email" inputmode="email" maxlength="254" spellcheck="false" placeholder="nome@empresa.com.br" aria-describedby="{i}-av" required>'
            f'<p class="cad-msg" id="{i}-av" role="status" aria-live="polite"></p>'
            '<button type="submit">Receber de graça</button></div>'
            '<p class="cad-hp" aria-hidden="true"><label>Deixe em branco <input tabindex="-1" autocomplete="off"></label></p>'
            '<p class="leg">Um e-mail por semana, na segunda. Para sair, um clique. Ao se cadastrar, você aceita os <a href="/termos/">termos</a> e a <a href="/privacidade/">privacidade</a>.</p>'
            '<noscript><p class="leg">O cadastro precisa de JavaScript. Se preferir, escreva para contato@nowhawk.com com os seus setores.</p></noscript></form>'
            '<div class="cad-ok" tabindex="-1" hidden><h2>Olhe o seu e-mail.</h2><p>Mandamos um link para <b></b>. Confirme e pronto: sem a confirmação, nada chega. Se não aparecer, olhe o spam.</p><p><button type="button" class="cad-volta">Errou o endereço? Corrija aqui</button></p></div></div>')


# ---------------------------------------------------------------- one signal
def sinal(s, rotulo, ancora=''):
    fontes = ''.join(f'<li>{link(n, u)}</li>' for n, u in s['fontes']) + (f'<li>{m(s["nota"])}</li>' if s.get('nota') else '')
    return (f'<article class="sg"{f" id={ancora}" if ancora else ""}><p class="m"><i class="{classe(s["peso"])}" aria-hidden="true"></i>{esc(rotulo)}, peso {s["peso"]} de 5</p>'
            f'<h3>{m(s["titulo"])}</h3><p class="t"><b>O fato:</b> {m(s["fato"])}</p><p class="t"><b>O que muda:</b> {m(s["muda"])}</p><ul class="f">{fontes}</ul></article>')


def dia(ed):
    return date.fromisoformat(ed['data'])


def titulo_ed(ed):
    return f'Semana de {extenso(dia(ed))}'


def pagina(out_dir, icon, rel, title, desc, corpo, ld, form=False, busca=True, caixa=False, foto=None):
    h = dv.page(title, desc, SITE + rel + '/', ld, icon, corpo, robots=None if busca else 'noindex, nofollow', caixa=caixa)
    h = h.replace('</style>', CSS + '</style>', 1)
    if foto:
        h = h.replace(f'{SITE}assets/{pecas.OG["pt"]}">', foto + '">')
    if not busca:  # the pages opened from the e-mail carry a signed link in the address: nothing is counted there
        h, n = re.subn(r'<script defer src="https://cloud\.umami\.is/script\.js"[^>]*></script>\n?', '', h)
        assert n == 1
        h = h.replace(' https://cloud.umami.is;', ';').replace(' https://gateway.umami.is;', f' {API};') if form else h
        assert 'umami' not in h, rel
    if form:
        h = h.replace('https://gateway.umami.is;', f'https://gateway.umami.is {API};')
        h = h.replace('</head>', '<script src="/assets/cadastro.js" defer></script>\n</head>', 1)
        assert API in h and 'cadastro.js' in h
    pecas.write(out_dir, rel, h)
    return SITE + rel + '/'


# ---------------------------------------------------------------- pages
PERGUNTAS = [
    ('O que é o Morning Brief?', 'É o briefing executivo semanal do NowHawk, entregue por e-mail como newsletter, em português, para quem decide em empresas no Brasil. Traz 3 fatos da semana e 1 sinal de cada setor escolhido, com o que muda, um peso de 1 a 5 e a fonte.'),
    ('O que é um briefing executivo?', 'É um resumo curto, feito para apoiar decisões: o fato, o que ele muda, o peso e a fonte. No Morning Brief, o fato vem sempre separado da avaliação.'),
    ('O briefing é feito sob medida para a minha empresa?', 'Não. A edição é a mesma para todos os leitores. Você escolhe só os setores que quer receber.'),
    ('Quanto custa?', 'Nada. É gratuito e não pede cartão.'),
    ('De onde vêm os fatos?', 'De fontes oficiais, como o Banco Central, o IBGE, as leis e o Diário Oficial. Quando um fato só existe na imprensa, dizemos o nome do veículo e deixamos o link. O texto é sempre nosso.'),
    ('Quem escreve?', 'O NowHawk, com apoio de inteligência artificial para pesquisar e escrever. Uma pessoa lê e aprova cada edição antes do envio.'),
    ('Posso trocar de setor ou sair?', 'Quando quiser. O link vem no fim de cada edição.'),
    ('Por que só seis setores?', 'Porque são os que têm boa fonte oficial toda semana. Tecnologia, saúde e mídia entram quando acharmos fontes à altura.'),
    ('E se numa semana não houver um bom sinal para o meu setor?', 'O bloco do setor não sai naquela semana. Preferimos isso a encher espaço.'),
]


def build_hub(out_dir, icon, eds):
    prox = edicoes.proxima()
    trail = [('Início', SITE), ('Morning Brief', URL)]
    title = 'Morning Brief, o briefing executivo semanal do NowHawk'
    desc = f'Briefing executivo no conteúdo, newsletter na entrega. Grátis, toda segunda, às {HORA}: 3 fatos da semana e 1 sinal de cada setor que você escolher, com a fonte.'
    ult = eds[0] if eds else None
    corpo = f'{dv.crumbs(trail)}\n<h1>Morning Brief.</h1>\n<p class="lead">Briefing executivo no conteúdo, newsletter na entrega. Toda segunda, às {HORA}, de graça, no seu e-mail: os 3 fatos da semana que mexem com os negócios no Brasil e 1 sinal de cada setor que você escolher.</p>\n'
    corpo += f'<section class="pl" id="receber" aria-label="Cadastro">{cadastro()}</section>\n<p class="note">A próxima edição sai na segunda, {extenso(prox, False)}.</p>\n'
    if ult:
        itens = ''.join(f'<li><a href="/morning-brief/{ult["data"]}/#{"s" + str(i)}"><b>{m(s["titulo"])}</b><span>{esc(s["tema"])}, peso {s["peso"]} de 5</span></a></li>' for i, s in enumerate(ult['gerais'], 1))
        corpo += (f'<section class="sec" aria-labelledby="b1"><h2 id="b1">{"A edição da semana" if edicoes.da_semana(ult) else "A última edição"}</h2><p>{titulo_ed(ult)}.</p><ul class="days">{itens}</ul>'
                  f'<p class="go"><a href="/morning-brief/{ult["data"]}/">Ler a edição inteira</a></p></section>\n')
    corpo += ('<section class="sec" aria-labelledby="b2"><h2 id="b2">O que vem em cada edição</h2><ul class="chg">'
              '<li><b>3 sinais para todos:</b> o fato, o que muda para o seu negócio, o peso de 1 a 5 e a fonte.</li>'
              '<li><b>1 sinal de cada setor</b> que você escolher.</li><li><b>Números da semana:</b> Selic, dólar, inflação e o que o mercado espera.</li>'
              '<li><b>Agenda:</b> as datas oficiais dos próximos dias.</li></ul>'
              '<p class="go"><a href="/briefing-executivo/">O que é um briefing executivo, com modelo para copiar</a></p></section>\n')
    if len(eds) > 1:
        corpo += ('<section class="sec" aria-labelledby="b3"><h2 id="b3">Edições anteriores</h2><ul class="days">' + ''.join(
            f'<li><a href="/morning-brief/{x["data"]}/"><b>{titulo_ed(x)}</b><span>{m(x["abertura"])}</span></a></li>' for x in eds[1:]) + '</ul></section>\n')
    corpo += '<section class="sec qa" aria-labelledby="b4"><h2 id="b4">Perguntas</h2>' + ''.join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in PERGUNTAS) + '</section>\n'
    ld = dv.about_ld(URL, title, desc, trail, ult['data'] if ult else '2026-12-28', 'CollectionPage')
    ld['@graph'].append({'@type': 'FAQPage', '@id': URL + '#faq', 'inLanguage': 'pt-BR', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in PERGUNTAS]})
    ld['@graph'].append(dict(PERIODICO, publisher=pecas.ORG))
    return pagina(out_dir, icon, 'morning-brief', title, desc, corpo, ld, form=True)


def build_edicao(out_dir, icon, eds, i):
    ed = eds[i]
    d, rel = dia(ed), f'morning-brief/{ed["data"]}'
    url = SITE + rel + '/'
    nome = titulo_ed(ed)
    trail = [('Início', SITE), ('Morning Brief', URL), (extenso(d), url)]
    title = pecas.titulo(ed['assunto'])
    desc = f'Morning Brief de {extenso(d)}. {ed["abertura"]}'
    corpo = (f'{dv.crumbs(trail)}\n<h1 style="font-size:clamp(42px,6.4vw,68px);line-height:1">{m(ed["abertura"])}</h1>\n'
             f'<p class="lead">Morning Brief, {nome[0].lower() + nome[1:]}.</p>\n<h2 class="bl">Os 3 sinais da semana</h2>\n'
             + ''.join(sinal(s, s['tema'], f's{n}') for n, s in enumerate(ed['gerais'], 1)))
    if ed.get('setores'):
        corpo += '<h2 class="bl">Por setor</h2>\n' + ''.join(sinal(ed['setores'][s], n, s) for s, n, _ in SETORES if s in ed['setores'])
    corpo += '<h2 class="bl">Números da semana</h2>\n<ul class="nn">' + ''.join(f'<li><span>{m(a)}</span><small>{m(c)}</small><b>{m(b)}</b></li>' for a, b, c in ed['numeros']) + '</ul>\n'
    if ed.get('agenda'):
        corpo += '<h2 class="bl">Na agenda</h2>\n<ul class="dt">' + ''.join(f'<li><b>{date.fromisoformat(x).strftime("%d/%m")}</b><span>{m(t)}</span></li>' for x, t in ed['agenda']) + '</ul>\n'
    if ed.get('perguntas'):
        corpo += '<h2 class="bl">Perguntas da semana</h2>\n<div class="qa">' + ''.join(f'<details><summary>{m(q)}</summary><p>{m(a)}</p></details>' for q, a in ed['perguntas']) + '</div>\n'
    corpo += (f'<p class="note" style="margin-top:30px">O fato vem da fonte. O peso e o que muda são avaliação do NowHawk. Texto preparado com apoio de inteligência artificial e aprovado por uma pessoa. {AVISO} {dv.FOCUS_LIC} '
              'Achou um erro? Veja as <a href="/correcoes/">correções</a>.</p>\n')
    corpo += f'<section class="pl" aria-labelledby="r1"><h2 id="r1" style="font:400 clamp(30px,4vw,40px)/1.08 var(--serif);margin:0 0 20px">Receba a próxima.</h2>{cadastro()}</section>\n'
    nav = [f'<a href="/morning-brief/{eds[i + 1]["data"]}/">{titulo_ed(eds[i + 1])}</a>' if i + 1 < len(eds) else '<a href="/morning-brief/">Todas as edições</a>',
           f'<a href="/morning-brief/{eds[i - 1]["data"]}/">{titulo_ed(eds[i - 1])}</a>' if i else '']
    corpo += f'<nav class="pn" aria-label="Outras edições">{"".join(nav)}</nav>\n'
    cites = sorted({u for s in ed['gerais'] + list(ed.get('setores', {}).values()) for _, u in s['fontes']})
    pub = (ed.get('aprovacao') or {}).get('em') or ed['data']
    ld = dv.article_ld(url, ed['assunto'], desc, max(pub, ed['data']), max(pub, ed['data']), trail, cites, ['Economia do Brasil', 'Negócios'])
    art = ld['@graph'][0]
    art.update({'isPartOf': dict(PERIODICO, publisher={'@id': SITE + '#org'}), 'articleSection': [s['tema'] for s in ed['gerais']] + [NOME[s] for s in ed.get('setores', {})]})
    if ed.get('perguntas'):
        ld['@graph'].append({'@type': 'FAQPage', '@id': url + '#respostas', 'inLanguage': 'pt-BR', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in ed['perguntas']]})
    capa = f'assets/edicoes/{ed["data"]}.png'
    tem = os.path.exists(os.path.join(pecas.ROOT, capa))
    if tem:
        art['image'] = SITE + capa
    u = pagina(out_dir, icon, rel, title, desc, corpo, ld, form=True, foto=SITE + capa if tem else None)
    return u, max(pub, ed['data'])


def build_setores(out_dir, icon, eds):
    rel, url = 'setores', SITE + 'setores/'
    trail = [('Início', SITE), ('Setores', url)]
    title = 'O que mudou na semana em cada setor | NowHawk'
    desc = 'Agronegócio, energia, serviços financeiros, indústria e logística, setor público e varejo: o sinal da semana de cada setor, com a fonte.'
    ult = eds[0] if eds else {'setores': {}}
    itens = ''.join(f'<li><a href="/setores/{s}/"><h2>{esc(n)}</h2><p>{m(ult["setores"][s]["titulo"]) if s in ult["setores"] else "Os sinais, as datas e o que muda nos impostos para " + esc(q) + "."}</p></a></li>' for s, n, q in SETORES)
    corpo = (f'{dv.crumbs(trail)}\n<h1>Setores.</h1>\n<p class="lead">Um sinal por semana em cada setor, com o fato, o que muda e a fonte.</p>\n<ul class="st">{itens}</ul>\n'
             f'<section class="pl" aria-labelledby="t1"><h2 id="t1" style="font:400 clamp(30px,4vw,40px)/1.08 var(--serif);margin:0 0 20px">Receba os seus toda segunda.</h2>{cadastro()}</section>\n<div class="fim"></div>')
    out = [pagina(out_dir, icon, rel, title, desc, corpo, dv.about_ld(url, title, desc, trail, eds[0]['data'] if eds else '2026-12-28', 'CollectionPage'), form=True)]
    hoje = datetime.now(pecas.BRT).date()
    ev = dv.agenda_events(hoje + timedelta(days=1), hoje + timedelta(days=100))
    for s, n, quem in SETORES:
        u = f'{url}{s}/'
        trail2 = trail + [(n, u)]
        meus = [(x, x['setores'][s]) for x in eds if s in x.get('setores', {})]
        t2 = f'{n}: o que mudou na semana | NowHawk'
        d2 = (f'{meus[0][1]["titulo"]}. Veja o que muda, as próximas datas e a reforma tributária no setor.' if meus else
              f'O que mexe com {quem}: o sinal da semana, as próximas datas oficiais e a reforma tributária em 2027.')
        c = f'{dv.crumbs(trail2)}\n<h1>{esc(n)}.</h1>\n<p class="lead">O que mexe com {esc(quem)}, com a fonte de cada linha.</p>\n'
        if meus:
            c += f'<h2 class="bl">{"O sinal da semana" if edicoes.da_semana(meus[0][0]) else "O último sinal"}</h2>\n{sinal(meus[0][1], "Semana de " + extenso(dia(meus[0][0]), False))}'
            c += f'<p class="go"><a href="/morning-brief/{meus[0][0]["data"]}/">Ler a edição inteira</a></p>\n'
        c += f'<section class="pl" aria-labelledby="v1"><h2 id="v1" style="font:400 clamp(30px,4vw,40px)/1.08 var(--serif);margin:0 0 20px">Receba toda segunda.</h2>{cadastro((s,))}</section>\n'
        prox, vistos = [], set()
        for d, _, nome, fonte, _u in ev:
            k = next((k for k in DATAS[s] if nome.startswith(k)), None)
            if k and k not in vistos:
                vistos.add(k)
                prox.append((d, 'Boletim Focus' if k == 'Boletim Focus' else nome.split(' (refer')[0].split(': os motivos')[0], fonte))
        if prox:
            c += '<h2 class="bl">Próximas datas</h2>\n<ul class="dt">' + ''.join(f'<li><b>{d.strftime("%d/%m")}</b><span>{esc(a)} ({esc(b)})</span></li>' for d, a, b in prox[:4]) + '</ul>\n<p class="go"><a href="/calendario-economico/">O calendário inteiro de 2027</a></p>\n'
        frases = next((f for k, _, f in reforma.SETORES if k == s), None)
        if frases:
            c += ('<h2 class="bl">Na reforma tributária</h2>\n<ul class="chg" style="margin-top:0">' + ''.join(f'<li>{x}</li>' for x in frases)
                  + f'</ul>\n<p class="go"><a href="/reforma-tributaria-2027/#{s}">A reforma inteira, com as datas</a></p>\n')
        if len(meus) > 1:
            c += '<h2 class="bl">Sinais anteriores</h2>\n<ul class="days" style="margin-top:0">' + ''.join(
                f'<li><a href="/morning-brief/{x["data"]}/#{s}"><b>{m(y["titulo"])}</b><span>{titulo_ed(x)}</span></a></li>' for x, y in meus[1:]) + '</ul>\n'
        c += f'<p class="note" style="margin-top:34px">{AVISO}</p>\n<div class="fim"></div>'
        out.append(pagina(out_dir, icon, f'setores/{s}', t2, d2, c, dv.about_ld(u, t2, d2, trail2, meus[0][0]['data'] if meus else '2026-12-28', 'CollectionPage'), form=True))
    return out


def build_passos(out_dir, icon):
    """The two pages opened from the e-mail. Out of search, and useless without the signed link."""
    nomes = esc(json.dumps(NOME, ensure_ascii=False))
    ruim = ('<section class="passo" id="ruim" data-passo tabindex="-1" hidden><h1>Este link não funciona.</h1><p class="lead" id="ruim-t"></p>'
            '<p><a class="btn btn-co" href="/morning-brief/">Ir para o Morning Brief</a></p></section>')
    c = (f'<div data-link="{nomes}" style="padding-top:40px">'
         '<section class="passo" id="confirma" data-passo tabindex="-1"><h1>Falta um clique.</h1>'
         f'<p class="lead">Confirme para receber o Morning Brief toda segunda, às {HORA}, em <b class="q-e">seu e-mail</b>.</p>'
         '<p style="margin:20px 0 0">Setores: <b id="q-s">os que você escolheu</b>.</p><p><button class="btn btn-co" id="go" type="button">Confirmar e começar</button></p>'
         '<p class="msg" id="msg" role="status" aria-live="polite"></p>'
         '<p class="note">É gratuito. Para parar, um clique no fim de qualquer edição. Ao confirmar, você aceita os <a href="/termos/">termos</a> e a <a href="/privacidade/">privacidade</a>.</p></section>'
         f'<section class="passo" id="pronto" data-passo tabindex="-1" hidden><h1>Pronto.</h1><p class="lead">A sua primeira edição chega na segunda, <b id="ok-d">a próxima</b>, às {HORA} (horário de Brasília).</p>'
         '<ul class="chg" style="margin-top:28px"><li>Ela vem de <b>brief@nowhawk.com</b>. Salve esse endereço nos seus contatos para não cair no spam.</li>'
         '<li>Para trocar de setor ou parar, use o link no fim de qualquer edição.</li></ul><p><a class="btn btn-co" href="/morning-brief/">Ler a edição da semana</a></p></section>'
         '<section class="passo" id="ja" data-passo tabindex="-1" hidden><h1>Este e-mail já está na lista.</h1><p class="lead">Está tudo certo: a próxima edição chega na segunda.</p>'
         '<p><a class="btn btn-co" href="/morning-brief/">Ler a edição da semana</a></p></section>' + ruim + '</div>\n<div class="fim"></div>')
    vazio = lambda rel, t: {'@context': 'https://schema.org', '@type': 'WebPage', 'url': SITE + rel + '/', 'name': t}
    t = 'Confirmar o Morning Brief | NowHawk'
    pagina(out_dir, icon, 'morning-brief/confirmar', t, 'Confirme o seu e-mail para começar a receber o Morning Brief.', c, vazio('morning-brief/confirmar', t), form=True, busca=False)
    c = (f'<div data-link="{nomes}" style="padding-top:40px">'
         '<section class="passo" id="abre" data-passo tabindex="-1"><h1>Suas escolhas.</h1><p class="lead">Abrindo as escolhas de <b class="q-e">seu e-mail</b>.</p><p class="msg" id="ab-m" role="status" aria-live="polite"></p></section>'
         '<section class="passo" id="escolhe" data-passo tabindex="-1" hidden><h1>Suas escolhas.</h1><p class="lead">Marque os setores que quer receber em <b class="q-e">seu e-mail</b>. Os&nbsp;3&nbsp;sinais gerais vêm sempre.</p>'
         f'<div class="cad"><form id="esc"><fieldset><legend class="cad-hp">Setores</legend>{caixas()}</fieldset><button type="submit" id="go">Salvar</button></form></div>'
         '<p class="msg" id="msg" role="status" aria-live="polite"></p><p><button class="lk" type="button" id="sai">Parar de receber o Morning Brief</button></p></section>'
         '<section class="passo" id="saiu" data-passo tabindex="-1" hidden><h1>Você saiu da lista.</h1><p class="lead">Não vamos mais mandar o Morning Brief para <b class="q-e">seu e-mail</b>. Para apagar também o cadastro, escreva para contato@nowhawk.com.</p>'
         '<p><a class="lk" href="/morning-brief/">Saiu sem querer? Cadastre-se de novo</a></p></section>'
         '<section class="passo" id="fora" data-passo tabindex="-1" hidden><h1>Este e-mail não está na lista.</h1><p class="lead">Ele não recebe o Morning Brief agora. Se quiser voltar, faça um novo cadastro.</p>'
         '<p><a class="btn btn-co" href="/morning-brief/">Ir para o Morning Brief</a></p></section>' + ruim + '</div>\n<div class="fim"></div>')
    t = 'Suas escolhas no Morning Brief | NowHawk'
    pagina(out_dir, icon, 'morning-brief/preferencias', t, 'Troque os setores ou pare de receber o Morning Brief.', c, vazio('morning-brief/preferencias', t), form=True, busca=False)


def build_all(out_dir, home_html):
    icon, _ = pecas.brand(home_html)
    eds = edicoes.no_ar()
    lm = eds[0]['data'] if eds else '2026-12-28'
    hoje = datetime.now(pecas.BRT).date()
    novo = bool(eds) and (hoje - dia(eds[0])).days <= 2
    rows = [(build_hub(out_dir, icon, eds), 'weekly', '0.9', lm, None)]
    fresh = [rows[0][0]] if novo else []
    for i in range(len(eds)):
        u, quando = build_edicao(out_dir, icon, eds, i)
        rows.append((u, 'yearly', '0.8' if i == 0 else '0.6', quando, None))
        if i == 0 and novo:
            fresh.append(u)
    for u in build_setores(out_dir, icon, eds):
        rows.append((u, 'weekly', '0.8', lm, None))
        if novo:
            fresh.append(u)
    import briefing
    rows.append((briefing.build(out_dir, icon, eds), 'weekly', '0.9', max(lm, briefing.ATUALIZADO), None))
    if (hoje - date.fromisoformat(briefing.ATUALIZADO)).days <= 7:
        fresh.append(briefing.URL)
    build_passos(out_dir, icon)
    return rows, fresh


def llms(eds):
    """Plain text of the latest edition, for llms-full.txt."""
    if not eds:
        return ''
    ed = eds[0]
    L = [f'\n## Morning Brief, edition of {ed["data"]} (in Portuguese)\n', ed['abertura'], '']
    for s in ed['gerais'] + [ed['setores'][k] for k, _, _ in SETORES if k in ed.get('setores', {})]:
        L.append(f'- {s["titulo"]}. {s["fato"]} Fonte: ' + '; '.join(f'{n}, {u}' for n, u in s['fontes']))
    L += [''] + [f'- {q} {a}' for q, a in ed.get('perguntas') or []]
    return '\n'.join(L) + '\n'
