"""/calendario-copom-2027/: the eight Copom meetings of the year, with the day of each decision and of each set of minutes.

The dates are the official ones (divulgacoes.COPOM, from the Banco Central's calendar). What the market expects for each
meeting comes from the last Boletim Focus. /copom/ stays as the page of the next meeting and of the rate in force."""
import os
from datetime import date, datetime, time, timedelta, timezone

import calendario
import divulgacoes as dv
import pecas
from pages import SITE, br, esc

ANOS = (2027,)
BCB_CAL = 'https://www.bcb.gov.br/controleinflacao/copom'
BCB_COMUNICADO = ('45.452', 'https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Comunicado&numero=45452')


def ics(reun, now):
    q = lambda s: s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,')
    L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//NowHawk//Calendario do Copom//PT-BR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
         'X-WR-CALNAME:' + q('Calendário do Copom, NowHawk'), 'X-WR-TIMEZONE:America/Sao_Paulo', 'REFRESH-INTERVAL;VALUE=DURATION:P1D', 'X-PUBLISHED-TTL:P1D']
    for a, b, code in reun:
        for tipo, d, h, m, nome in (('decisao', b, 18, 30, 'Copom: decisão sobre a Selic'), ('ata', dv.ata_do(b), 8, 0, 'Ata do Copom')):
            t = datetime.combine(d, time(h, m), tzinfo=dv.BRT).astimezone(timezone.utc)
            L += ['BEGIN:VEVENT', f'UID:copom-{tipo}-{b.isoformat()}@nowhawk.com', 'DTSTAMP:' + now.strftime('%Y%m%dT%H%M%SZ'), 'DTSTART:' + t.strftime('%Y%m%dT%H%M%SZ'),
                  'DTEND:' + (t + timedelta(minutes=30)).strftime('%Y%m%dT%H%M%SZ'), 'SUMMARY:' + q(nome),
                  'DESCRIPTION:' + q('Calendário do Banco Central. nowhawk.com/calendario-copom-2027'), 'TRANSP:TRANSPARENT', 'END:VEVENT']
    return '\r\n'.join(calendario.dobra(x) for x in L + ['END:VCALENDAR']) + '\r\n'


def build(out_dir, icon_tag, today, focus_last, data):
    return [_build(out_dir, icon_tag, today, y, focus_last, data) for y in ANOS]


def _build(out_dir, icon_tag, today, year, focus_last, data):
    url = f'{SITE}calendario-copom-{year}/'
    now = datetime.now(timezone.utc)
    reun = [(date.fromisoformat(a), date.fromisoformat(b), c) for a, b, c in dv.COPOM if b[:4] == str(year)]
    exp = {r['reuniao']: r['m'] for r in (focus_last or {}).get('selic_reunioes') or []}
    sel = dv.load(os.path.join(dv.DATA, 'selic.json'), {})
    ch = sel.get('mudancas') or []
    selic = ((data.get('indicadores') or {}).get('selic') or {}).get('value')
    prox = next((r for r in reun if r[1] >= today), None)
    dois = lambda a, b: f'{a.day} e {b.day}' if a.month == b.month else f'{a.day}/{a.month:02d} e {b.day}/{b.month:02d}'
    quando = lambda d: f'{dv.DIAS[d.weekday()]}, {dv.dmy(d)}'
    title = f'Calendário do Copom {year}: datas das {len(reun)} reuniões | NowHawk'
    desc = (f'As {len(reun)} reuniões do Copom em {year}, com o dia da decisão da Selic e o da ata. '
            + (f'A próxima decisão sai em {dv.dmy(prox[1])}, no fim da tarde.' if prox else ''))
    lead = (f'O Copom se reúne {len(reun)} vezes em {year}. ' + (f'A próxima decisão sobre a Selic sai na {quando(prox[1])}, no fim da tarde.' if prox else 'Todas as reuniões do ano já aconteceram.'))
    cards = ''
    if prox:
        cards += f'<div><b>{prox[1]:%d/%m}</b><span>próxima decisão</span></div><div><b>{dv.ata_do(prox[1]):%d/%m}</b><span>ata dessa reunião</span></div>'
    if selic is not None:
        cards += f'<div><b>{br(selic, 2)}%</b><span>Selic hoje, ao ano</span></div>'
    trs = ''
    for a, b, code in reun:
        ata = dv.ata_do(b)
        if b < today and sel.get('ultimo_dia', '') > b.isoformat():
            antes, depois = dv.selic_at(ch, b), dv.selic_at(ch, b + timedelta(days=1))
            nota = '' if None in (antes, depois) else (f'Manteve em {br(depois, 2)}%' if abs(depois - antes) < 0.001 else f'{"Subiu" if depois > antes else "Cortou"} para {br(depois, 2)}%')
        else:
            nota = f'Mercado espera {br(exp[code], 2)}%' if exp.get(code) is not None else 'Fim da tarde'
        trs += (f'<tr{" class=now" if prox and b == prox[1] else ""}><th scope="row" style="white-space:normal"><span class="nq">{dois(a, b)}</span> <span class="nq">de {dv.MESES[b.month - 1]}</span></th>'
                f'<td><b>{b:%d/%m}</b><small>{nota}</small></td>'
                f'<td><b>{ata:%d/%m}</b><small>{dv.DIAS[ata.weekday()].capitalize()}, 8h</small></td></tr>')
    sempre = ('A decisão sai no segundo dia, uma quarta-feira.' if all(b.weekday() == 2 for _, b, _ in reun) else 'A decisão sai no segundo dia.')
    fora = [(b, dv.ata_do(b)) for _, b, _ in reun if b.isoformat() in dv.ATA_FORA_DA_TERCA]
    excecao = f' A ata de {dv.MESES[fora[0][0].month - 1]} sai na {dv.DIAS[fora[0][1].weekday()]}, porque a terça é feriado.' if fora else ''
    foc = f' O que o mercado espera: <a href="/boletim-focus/">Boletim Focus</a> de {dv.dmy(date.fromisoformat(focus_last["publicado"]))}.' if focus_last and any(c in exp for _, _, c in reun) else ''
    lista = ', '.join(f'{dois(a, b)} de {dv.MESES[b.month - 1]}' for a, b, _ in reun[:-1]) + f' e {dois(*reun[-1][:2])} de {dv.MESES[reun[-1][1].month - 1]}'
    faq = [(f'Quando são as reuniões do Copom em {year}?', f'Em {lista}. A decisão sai no segundo dia.')]
    if prox:
        faq.append(('Quando é a próxima reunião do Copom?', f'Em {dv.meeting_txt(prox[0], prox[1])}. A decisão sai na {quando(prox[1])}.'))
    faq += [('A que horas sai a decisão?', 'No fim da tarde do segundo dia, depois do fechamento do mercado, no site do Banco Central.'),
            ('Quando a nova Selic começa a valer?', 'No dia seguinte ao da decisão.'),
            ('Quando sai a ata do Copom?', 'Na terça-feira seguinte à reunião, às 8h.' + excecao),
            ('O Banco Central pode mudar as datas?', 'Pode. Ele também pode convocar uma reunião fora do calendário.')]
    trail = [('Início', SITE), ('Copom', SITE + 'copom/'), (f'Calendário de {year}', url)]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'pt-BR',
         'isPartOf': {'@id': SITE + '#website'}, 'publisher': pecas.ORG, 'breadcrumb': {'@id': url + '#crumbs'}, 'dateModified': dv.z(now),
         'about': 'Copom, taxa Selic', 'citation': [BCB_CAL, BCB_COMUNICADO[1]]},
        pecas.crumbs_ld(url, trail),
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': 'pt-BR', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]}
    html = f'''{dv.crumbs(trail)}
<h1>Calendário do Copom {year}.</h1>
<p class="lead">{esc(lead)}</p>
<div class="big3 tres">{cards}</div>
<section class="sec" aria-labelledby="r-t"><h2 id="r-t">As {len(reun)} reuniões do ano</h2>
<p>{sempre}</p>
<table class="tbl datas"><thead><tr><th scope="col">Reunião</th><th scope="col">Dia da decisão</th><th scope="col">Dia da ata</th></tr></thead><tbody>{trs}</tbody></table>
<p class="src2">Datas: <a href="{BCB_CAL}" target="_blank" rel="noopener">calendário do Banco Central</a>, <a href="{esc(BCB_COMUNICADO[1])}" target="_blank" rel="noopener">Comunicado {BCB_COMUNICADO[0]}</a>.{foc}{excecao}</p></section>
<section class="sec" aria-labelledby="a-t"><h2 id="a-t">Leve as datas para a sua agenda</h2>
<p>São {len(reun) * 2} avisos no ano: o dia de cada decisão e o de cada ata.</p>
<ul class="duas"><li><a href="webcal://nowhawk.com/calendario-copom.ics">Assinar no iPhone ou no Outlook</a></li><li><a href="/calendario-copom.ics" download>Baixar o arquivo</a></li></ul></section>
<section class="sec" aria-labelledby="e-t"><h2 id="e-t">Onde essa data pesa na empresa</h2>
<ul class="chg"><li><b>Dívida pós-fixada:</b> a parcela ligada ao CDI acompanha a Selic, e a taxa nova vale já no dia seguinte.</li>
<li><b>Crédito novo:</b> quem vai renegociar pode comparar as propostas antes e depois da decisão.</li>
<li><b>Orçamento:</b> a ata explica os motivos da decisão. É ali que se lê o que o Banco Central está olhando.</li></ul></section>
<section class="sec qa" aria-labelledby="qa-t"><h2 id="qa-t">Perguntas</h2>
{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)}</section>
<p class="note">Veja também a <a href="/copom/">Selic hoje e a próxima reunião</a>, o <a href="/calendario-ipca-2027/">calendário do IPCA de 2027</a> e o <a href="/calendario-economico/">calendário econômico de {year}</a>.</p>
'''
    pecas.write(out_dir, f'calendario-copom-{year}', dv.page(title, desc, url, ld, icon_tag, html).replace('</style>', '.nq{display:inline-block;white-space:nowrap}@media(max-width:560px){.datas th:first-child{width:35%}}@media(max-width:355px){.datas tbody th{font-size:14px}}</style>', 1))
    with open(os.path.join(out_dir, 'calendario-copom.ics'), 'w', encoding='utf-8', newline='') as f:
        f.write(ics(reun, now))
    return url
