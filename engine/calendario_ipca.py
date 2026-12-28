"""/calendario-ipca-2027/: when the IPCA and the IPCA-15 come out, month by month.

Only a date confirmed by the IBGE is shown as a date. For the other months the page shows the days on which the index came
out in the past years (data/ipca-datas.json, official dates of 2022 to 2026), and says it is NowHawk's own reading.
The confirmed dates come from data/agenda-ano.json, which engine/historico.py refreshes every hour, so a new date enters by itself.
In December, agenda-ano.json moves on to the next year: before that, copy the dates of the year into data/ipca-datas.json."""
import os
from datetime import date, datetime, timedelta, timezone

import calendario
import divulgacoes as dv
import pecas
from pages import SITE, br, esc

ANOS = (2027,)
IBGE_CAL = 'https://www.ibge.gov.br/calendario/mensal.html'
IBGE_IPCA = 'https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9256-indice-nacional-de-precos-ao-consumidor-amplo.html?=&t=calendario'
IBGE_CESTA = 'https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/48806-com-inclusao-de-nova-area-ipca-e-inpc-atualizam-suas-cestas'
IBGE_EXPLICA = 'https://www.ibge.gov.br/explica/inflacao.php'
CARNAVAL = {2027: date(2027, 2, 9)}
SERIES = (('ipca', 'IPCA, a inflação', 1), ('ipca15', 'IPCA-15, a prévia', 0))     # key, name in agenda-ano.json, months between reference and release


def confirmadas(key, nome):
    """{(year, month) of reference: release date}, from the IBGE calendar and from the saved history."""
    out = {}
    for d, ref in dv.load(os.path.join(dv.DATA, 'ipca-datas.json'), {}).get(key) or []:
        out[(int(ref[:4]), int(ref[5:]))] = date.fromisoformat(d)
    for it in dv.load(os.path.join(dv.DATA, 'agenda-ano.json'), {}).get('ibge') or []:
        if it['nome'].startswith(nome) and len(it.get('ref') or '') == 7:
            out[(int(it['ref'][3:]), int(it['ref'][:2]))] = date.fromisoformat(it['data'])
    return out


def linhas(key, nome, atraso, year):
    """One row for each release month of the year: (reference year, reference month, release month, date or None, first day, last day)."""
    conf, rows = confirmadas(key, nome), []
    for m in range(1, 13):
        ry, rm = (year, m) if not atraso else (year if m > 1 else year - 1, m - 1 or 12)
        dias = [d.day for (y, r), d in conf.items() if r == rm and d.month == m and d.year < year]
        rows.append((ry, rm, m, conf.get((ry, rm)), min(dias), max(dias)))
    return rows


def celula(sigla, r, today):
    ry, rm, m, d, a, b = r
    que = f'{sigla} de {dv.MESES[rm - 1]}' + (f' de {ry}' if rm == 12 and m == 1 else '')
    if d:
        return f'<td><b>{d:%d/%m}</b><small>{que}. {"Já saiu" if d < today else "Confirmada"}</small></td>'
    return f'<td>{a} a {b}<small>{que}</small></td>'


def tabela(ip, i15, today, prox):
    """One row for each month of the calendar, with the two releases of that month."""
    trs = ''.join(f'<tr{" class=now" if x[3] and x[3] == prox else ""}><th scope="row">{dv.MESES[x[2] - 1].capitalize()}</th>'
                  f'{celula("IPCA", x, today)}{celula("IPCA-15", y, today)}</tr>' for x, y in zip(ip, i15))
    return ('<table class="tbl datas"><thead><tr><th scope="col">Mês</th><th scope="col">Dia do IPCA</th><th scope="col">Dia do IPCA-15</th></tr></thead>'
            f'<tbody>{trs}</tbody></table>')


def ics(ev, now):
    q = lambda s: s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,')
    L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//NowHawk//Calendario do IPCA//PT-BR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
         'X-WR-CALNAME:' + q('Calendário do IPCA, NowHawk'), 'X-WR-TIMEZONE:America/Sao_Paulo', 'REFRESH-INTERVAL;VALUE=DURATION:P1D', 'X-PUBLISHED-TTL:P1D']
    for d, sigla, ry, rm in ev:
        t = datetime(d.year, d.month, d.day, 9, 0, tzinfo=dv.BRT).astimezone(timezone.utc)
        L += ['BEGIN:VEVENT', f'UID:{sigla.lower()}-{ry}-{rm:02d}@nowhawk.com', 'DTSTAMP:' + now.strftime('%Y%m%dT%H%M%SZ'), 'DTSTART:' + t.strftime('%Y%m%dT%H%M%SZ'),
              'DTEND:' + (t + timedelta(minutes=30)).strftime('%Y%m%dT%H%M%SZ'), 'SUMMARY:' + q(f'{sigla} de {dv.MESES[rm - 1]} de {ry}'),
              'DESCRIPTION:' + q('Data confirmada pelo IBGE. nowhawk.com/calendario-ipca-2027'), 'TRANSP:TRANSPARENT', 'END:VEVENT']
    return '\r\n'.join(calendario.dobra(x) for x in L + ['END:VCALENDAR']) + '\r\n'


def build(out_dir, icon_tag, today):
    return [_build(out_dir, icon_tag, today, y) for y in ANOS]


def _build(out_dir, icon_tag, today, year):
    url = f'{SITE}calendario-ipca-{year}/'
    now = datetime.now(timezone.utc)
    ip, i15 = (linhas(k, n, a, year) for k, n, a in SERIES)
    nip = next((r for r in ip if r[3] and r[3] >= today), None)
    ok = [r for r in ip if r[3]]
    ref = lambda r: f'{dv.MESES[r[1] - 1]} de {r[0]}'
    quando = lambda d: f'{dv.DIAS[d.weekday()]}, {dv.dmy(d)}'
    jan = next(r for r in ip if (r[0], r[1]) == (year, 1))
    meses = dv.ipca_months()
    ult = meses[-1] if meses else None
    title = f'Calendário do IPCA {year}: quando sai cada mês | NowHawk'
    desc = ((f'O IPCA de {ref(nip)} sai em {dv.dmy(nip[3])}, às 9h. ' if nip else '')
            + f'As datas de {year} que o IBGE já confirmou, mês a mês, e os dias em que o IPCA costuma sair.')
    if len(ok) == 1:
        situ = f'É a única data do IPCA em {year} que o IBGE já confirmou.'
    elif len(ok) == 12:
        situ = f'O IBGE já confirmou as 12 datas de {year}.'
    else:
        situ = f'O IBGE já confirmou {len(ok)} das 12 datas de {year}.'
    lead = (f'O IPCA de {ref(nip)} sai na {quando(nip[3])}, às 9h. {situ}' if nip else situ) + ('' if len(ok) == 12 else ' As outras entram aqui assim que ele publicar.')
    cards = ''
    if nip:
        cards += f'<div><b>{nip[3]:%d/%m}</b><span>próximo IPCA, de {dv.MESES[nip[1] - 1]}</span></div>'
    if ult:
        cards += (f'<div><b>{br(ult[1]["mes"], 2)}%</b><span>IPCA de {dv.MESES[ult[0].month - 1]}, o último</span></div>'
                  f'<div><b>{br(ult[1]["doze"], 2)}%</b><span>em 12 meses</span></div>')
    todas = all(r[3] for r in ip + i15)
    legenda = 'Todas as datas já foram confirmadas pelo IBGE.' if todas else 'Em azul, a data que o IBGE confirmou. Nas outras, os dias em que o índice costuma sair naquele mês.'
    copom = next((date.fromisoformat(b) for a, b, _ in dv.COPOM if nip and date.fromisoformat(b) > nip[3]), None)
    carn = CARNAVAL.get(year)
    fev = (f' Em {year}, o Carnaval cai em {carn.day} de {dv.MESES[carn.month - 1]}, dentro dos dias em que o IPCA de janeiro costuma sair.'
           if carn and not jan[3] and jan[4] <= carn.day <= jan[5] else '')
    faq = []
    if nip:
        faq.append((f'Quando sai o IPCA de {ref(nip)}?', f'Na {quando(nip[3])}, às 9h, pelo calendário do IBGE.'))
    if (nip or [0, 0])[:2] != (year, 1):
        faq.append((f'Quando sai o IPCA de janeiro de {year}?', f'Na {quando(jan[3])}, pelo calendário do IBGE.' if jan[3] else
                    f'Em fevereiro. O IBGE ainda não confirmou o dia. De 2022 a 2026, ele saiu entre os dias {jan[4]} e {jan[5]} de fevereiro.'))
    faq += [('Que horas o IBGE divulga o IPCA?', 'Às 9h da manhã, no horário de Brasília.'),
            ('Quando sai o INPC?', 'No mesmo dia do IPCA. Foi assim em todas as divulgações de 2022 a 2026.'),
            ('Qual é a diferença entre o IPCA e o IPCA-15?', 'Muda o período em que os preços são coletados. O IPCA-15 vai, em geral, do dia 16 do mês anterior ao dia 15 do mês. '
             'Ele sai antes e funciona como uma prévia do IPCA.')]
    if year == 2027:
        faq.append(('O que muda no IPCA em 2027?', 'A cesta de produtos e serviços. A nova entra no IPCA e no INPC no resultado de janeiro, que sai em fevereiro, e no IPCA-15 em fevereiro.'))
    cesta = '' if year != 2027 else f'''<section class="sec" aria-labelledby="c-t"><h2 id="c-t">O IPCA de 2027 tem uma cesta nova</h2>
<p>O IBGE atualizou a lista do que as famílias compram e o peso de cada item. A cesta nova vale para o IPCA e o INPC a partir do resultado de janeiro, que sai em fevereiro. No IPCA-15, vale a partir de fevereiro.</p>
<ul class="chg"><li><b>Entram:</b> tablets, vacinas, energéticos, isotônicos, acessórios de celular e motos usadas.</li>
<li><b>Saem:</b> correios, plano de telefonia fixa e artigos de armarinho.</li>
<li><b>Tamanho:</b> o cálculo do IPCA passa de 377 para 353 subitens.</li>
<li><b>Lugar novo:</b> Cuiabá entra na pesquisa.</li></ul>
<p class="src2">Fonte: <a href="{IBGE_CESTA}" target="_blank" rel="noopener">IBGE, 30/11/2026</a>.</p></section>
'''
    trail = [('Início', SITE), ('IPCA', SITE + 'ipca/'), (f'Calendário de {year}', url)]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'pt-BR',
         'isPartOf': {'@id': SITE + '#website'}, 'publisher': pecas.ORG, 'breadcrumb': {'@id': url + '#crumbs'}, 'dateModified': dv.z(now),
         'about': 'IPCA, inflação no Brasil', 'citation': [IBGE_CAL, IBGE_IPCA] + ([IBGE_CESTA] if cesta else [])},
        pecas.crumbs_ld(url, trail),
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': 'pt-BR', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]}
    html = f'''{dv.crumbs(trail)}
<h1>Calendário do IPCA {year}.</h1>
<p class="lead">{esc(lead)}</p>
<div class="big3 tres">{cards}</div>
<section class="sec" aria-labelledby="i-t"><h2 id="i-t">Quando sai, mês a mês</h2>
<p>{legenda}</p>
{tabela(ip, i15, today, nip[3] if nip else None)}
<p class="src2">O IPCA-15 é a prévia do IPCA. Datas confirmadas: <a href="{IBGE_IPCA}" target="_blank" rel="noopener">calendário do IBGE</a>. Os dias em que costuma sair são uma conta do NowHawk com as datas oficiais de 2022 a 2026. Não são previsão do IBGE.{fev}</p></section>
<section class="sec" aria-labelledby="a-t"><h2 id="a-t">Leve as datas para a sua agenda</h2>
<p>Assine o calendário e cada data nova entra sozinha, assim que o IBGE confirmar. Só entram datas confirmadas.</p>
<ul class="duas"><li><a href="webcal://nowhawk.com/calendario-ipca.ics">Assinar no iPhone ou no Outlook</a></li><li><a href="/calendario-ipca.ics" download>Baixar o arquivo</a></li></ul></section>
{cesta}<section class="sec" aria-labelledby="e-t"><h2 id="e-t">Onde essa data pesa na empresa</h2>
<ul class="chg"><li><b>Contratos e aluguéis:</b> quem corrige pelo IPCA só fecha a conta quando sai o número do mês combinado.</li>
<li><b>Salários:</b> as negociações costumam olhar o INPC, que sai no mesmo dia.</li>
<li><b>Juros:</b> o Banco Central usa o IPCA na meta de inflação.{f" Depois do IPCA de {dv.MESES[nip[1] - 1]}, a próxima decisão do Copom é em {dv.dmy(copom)}." if copom else ""}</li></ul></section>
<section class="sec qa" aria-labelledby="qa-t"><h2 id="qa-t">Perguntas</h2>
{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)}
<p class="src2">Fonte das definições: <a href="{IBGE_EXPLICA}" target="_blank" rel="noopener">IBGE Explica</a>. As datas podem mudar; confira sempre a fonte.</p></section>
<p class="note">Veja também o <a href="/ipca/">IPCA mês a mês</a>, o <a href="/copom/">Copom</a> e o <a href="/calendario-economico/">calendário econômico de {year}</a>.</p>
'''
    pecas.write(out_dir, f'calendario-ipca-{year}', dv.page(title, desc, url, ld, icon_tag, html))
    ev = sorted([(r[3], s, r[0], r[1]) for s, rows in (('IPCA', ip), ('IPCA-15', i15)) for r in rows if r[3]])
    with open(os.path.join(out_dir, 'calendario-ipca.ics'), 'w', encoding='utf-8', newline='') as f:
        f.write(ics(ev, now))
    return url
