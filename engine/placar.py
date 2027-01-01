"""/placar-do-focus/: what the market expected for each year, in the last Focus reading of the year before, against what happened.

data/placar.json holds the forecasts and the outcomes since 2002, read once from the open data of the Banco Central. The IPCA of
the last year enters by itself, from data/ipca.json, on the day the IBGE publishes it. The dollar follows the yardstick the survey
used: the last day of the year for forecasts up to 2021's, the average of December from 2022's on."""
import csv
import os
import statistics as st
from datetime import date, datetime, timezone

import divulgacoes as dv
import pecas
from pages import SITE, br, esc

SLUG = 'placar-do-focus'
NOMES = {'ipca': 'Inflação', 'selic': 'Selic', 'dolar': 'Dólar'}
SGS = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{}/dados?formato=json&dataInicial=01/12/2002&dataFinal=31/12/2025'
REGRA = 'https://agenciabrasil.ebc.com.br/economia/noticia/2021-01/banco-central-anuncia-mudancas-no-boletim-focus'

CSS = """
.pq{margin:44px 0 0}.leg+.pq{margin-top:30px}.pq h3{font:400 clamp(25px,3.2vw,31px)/1.12 var(--serif);margin:0}.pq>p{margin:8px 0 0;max-width:55ch}
.gr{display:block;width:100%;height:auto;margin:18px 0 0;overflow:visible}.gr text{font:500 13px var(--sans);fill:var(--mute)}.gr .v{font-weight:600;fill:var(--ink)}
.gr.cel{display:none}.leg{display:flex;flex-wrap:wrap;gap:6px 22px;margin:18px 0 0;padding:0;list-style:none;font-size:15px}
.leg li{display:flex;align-items:center;gap:8px}.leg i{width:13px;height:13px;border-radius:3px;background:var(--sig)}.leg .b i{background:var(--co)}
.um{margin:10px 0 0;border-bottom:1px solid var(--rule)}.um summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;min-height:52px;font-weight:600;color:var(--co)}
.um summary::-webkit-details-marker{display:none}.um summary::after{content:"+";font:300 26px/1 var(--sans)}.um[open] summary::after{transform:rotate(45deg)}.um .tbl{margin:4px 0 22px}
.pl td,.pl th{white-space:nowrap}.pl tbody th{font-weight:600}.sec .tbl{margin-top:20px}.nw{white-space:nowrap}
@media(max-width:620px){.gr.pc{display:none}.gr.cel{display:block}.pl th,.pl td{padding:11px 9px;font-size:15px}.pl thead th{font-size:13.5px}.pl.q td,.pl.q th{white-space:normal}}
@media(max-width:350px){.pl th,.pl td{padding:11px 6px;font-size:14px}.pl thead th{font-size:12.5px}}
"""


def num(v, k, sinal=False):
    s = '+' if sinal and v > 0 else '−' if sinal and v < 0 else ''
    v = abs(v) if sinal else v
    return s + (f'R$ {br(v, 2)}' if k == 'dolar' and not sinal else f'{br(v, 1)}%' if k == 'dolar' else f'{br(v, 2)}' if sinal else f'{br(v, 2)}%')


def pts(v):
    return f'{br(v, 2)} ponto' + ('' if v < 2 else 's')


def erro(k, proj, res):
    return (res / proj - 1) * 100 if k == 'dolar' else res - proj


def series():
    d = dv.load(os.path.join(dv.DATA, 'placar.json'), None)
    ip = (dv.load(os.path.join(dv.DATA, 'ipca.json'), {}).get('meses') or {})
    A = {int(y): v for y, v in d['anos'].items()}
    for y, v in A.items():  # the inflation of the year enters by itself when the IBGE publishes December
        if v['ipca'][1] is None and ip.get(f'{y}12', {}).get('doze') is not None:
            v['ipca'][1] = ip[f'{y}12']['doze']
    S = {k: {y: (v[k][0], v[k][1], erro(k, *v[k])) for y, v in sorted(A.items()) if v[k][1] is not None} for k in NOMES}
    # the simplest rival of a forecast: nothing changes. The dollar of the day the forecast was made, last year's IPCA and Selic.
    ant = {'ipca': lambda y: S['ipca'][y - 1][1], 'selic': lambda y: S['selic'][y - 1][1], 'dolar': lambda y: d['dolar_fim'][str(y - 1)]}
    teste = {}
    for k in NOMES:
        ys = [y for y in S[k] if 2003 <= y <= 2025]
        teste[k] = (st.mean(abs(S[k][y][2]) for y in ys), st.mean(abs(erro(k, ant[k](y), S[k][y][1])) for y in ys), len(ys))
    return d, A, S, teste


def grafico(s, k, cel):
    """Columns from the zero line, which is the forecast: up, the outcome came above it; down, below."""
    W, H, top, bot = (350, 210, 24, 26) if cel else (780, 260, 26, 28)
    ys = sorted(s)
    hi, lo = max(v[2] for v in s.values()), min(v[2] for v in s.values())
    esc_y = (H - top - bot - 18) / (hi - lo)
    zero = top + hi * esc_y
    passo = W / len(ys)
    larg = passo * .62
    grandes = sorted(ys, key=lambda y: -abs(s[y][2]))[:3]
    o = ''
    for i, y in enumerate(ys):
        e, x = s[y][2], i * passo + (passo - larg) / 2
        h = max(abs(e) * esc_y, 2)
        cor = '#FF5B3A' if e > 0 else '#1534C9'
        o += (f'<rect x="{x:.1f}" y="{zero - h if e > 0 else zero:.1f}" width="{larg:.1f}" height="{h:.1f}" rx="2.5" fill="{cor if abs(e) > .004 else "#5B6072"}">'
              f'<title>{y}: projeção {num(s[y][0], k)}, resultado {num(s[y][1], k)}</title></rect>')
        if y in grandes:
            c = min(max(x + larg / 2, 20), W - 20)
            o += f'<text class="v" x="{c:.1f}" y="{zero - h - 7 if e > 0 else zero + h + 15:.1f}" text-anchor="middle">{num(e, k, True)}</text>'
        if (y - ys[0]) % (6 if cel else 4) == 0 or (y == ys[-1] and (y - ys[0]) % (6 if cel else 4) > 2):
            o += f'<text x="{min(max(x + larg / 2, 16), W - 16):.1f}" y="{H - 4}" text-anchor="middle">{y}</text>'
    return (f'<svg class="gr {"cel" if cel else "pc"}" viewBox="0 0 {W} {H}" aria-hidden="true">{o}'
            f'<line x1="0" x2="{W}" y1="{zero:.1f}" y2="{zero:.1f}" stroke="#0A0F24" stroke-width="1.5"/></svg>')


def tabela(s, k):
    linhas = ''.join(f'<tr><th scope="row">{y}</th><td>{num(p, k)}</td><td>{num(r, k)}</td><td>{num(e, k, True) if abs(e) > .004 else "0,00"}</td></tr>' for y, (p, r, e) in sorted(s.items(), reverse=True))
    return (f'<table class="tbl pl"><thead><tr><th scope="col">Ano</th><th scope="col">Projeção</th><th scope="col">Resultado</th><th scope="col">Diferença</th></tr></thead>'
            f'<tbody>{linhas}</tbody></table>')


def build(out_dir, icon_tag, today, focus_last):
    d, A, S, teste = series()
    url = f'{SITE}{SLUG}/'
    now = datetime.now(timezone.utc)
    tip = {k: st.median(abs(v[2]) for v in S[k].values()) for k in NOMES}
    n = {k: len(S[k]) for k in NOMES}
    acima = {k: sum(v[2] > .004 for v in S[k].values()) for k in NOMES}
    y0, y1 = min(A), max(A)
    ip, se, do = S['ipca'], S['selic'], S['dolar']
    certos = [y for y, v in se.items() if abs(v[2]) < .004]
    longe_s = sum(abs(v[2]) > 2 for v in se.values())
    longe_d = sum(abs(v[2]) > 10 for v in do.values())
    maior = {k: max(S[k], key=lambda y: abs(S[k][y][2])) for k in NOMES}
    title = f'O Boletim Focus acerta? O placar desde {y0} | NowHawk'
    desc = (f'O que o mercado projetou para inflação, Selic e dólar, ano a ano, e o que aconteceu. Erro típico: {pts(tip["ipca"])} no IPCA, '
            f'{pts(tip["selic"])} na Selic e {br(tip["dolar"], 0)}% no dólar.')
    trail = [('Início', SITE), ('Boletim Focus', SITE + 'boletim-focus/'), ('Placar', url)]

    # the year that is closing
    fim = A[y1]
    fecha = lambda k: S[k].get(y1)
    ipc_dia = '12/01' if y1 == 2026 else 'janeiro'
    pend = {'ipca': f'sai em {ipc_dia}', 'dolar': 'fecha em janeiro', 'selic': 'em aberto'}
    l26 = ''.join(f'<tr><th scope="row">{NOMES[k]}</th><td>{num(fim[k][0], k)}</td>' + (f'<td>{num(fecha(k)[1], k)}</td><td>{num(fecha(k)[2], k, True)}</td>'
                  if fecha(k) else f'<td colspan="2">{pend[k]}</td>') + '</tr>' for k in ('selic', 'ipca', 'dolar'))

    # next year, with the margin of the past
    prox = ''
    yp = str(y1 + 1)
    if focus_last and yp in (focus_last.get('years') or []):
        m = {k: (((focus_last['anuais'].get(i) or {}).get(yp)) or {}).get('m') for k, i in (('ipca', 'IPCA'), ('selic', 'Selic'), ('dolar', 'Câmbio'))}
        faixa = lambda k: ((m[k] * (1 - tip[k] / 100), m[k] * (1 + tip[k] / 100)) if k == 'dolar' else (m[k] - tip[k], m[k] + tip[k]))
        lp = ''.join(f'<tr><th scope="row">{NOMES[k]}</th><td>{num(m[k], k)}</td><td>{num(faixa(k)[0], k)} a <span class="nw">{num(faixa(k)[1], k)}</span></td></tr>' for k in ('ipca', 'selic', 'dolar') if m[k] is not None)
        prox = f'''<section class="sec" aria-labelledby="o-t"><h2 id="o-t">Como usar no orçamento de {yp}</h2>
<p>A faixa soma e subtrai o erro típico da projeção de hoje. Não é garantia: em metade dos anos, o resultado ficou fora dela.</p>
<table class="tbl pl q"><thead><tr><th scope="col">Para {yp}</th><th scope="col">Projeção</th><th scope="col">Faixa com o erro típico</th></tr></thead><tbody>{lp}</tbody></table>
<p class="src2">Projeções do <a href="/boletim-focus/">Boletim Focus</a> de {dv.dmy(date.fromisoformat(focus_last["publicado"]))}.</p>
<ul class="chg"><li><b>Faça a conta com a faixa,</b> não só com o número do meio.</li>
<li><b>Comece pelo lado que pesa.</b> Quem tem dívida pós-fixada testa a Selic de cima. Quem importa testa o dólar de cima, e quem exporta, o de baixo.</li>
<li><b>Marque a revisão.</b> O Focus muda toda segunda. Refaça a conta quando a projeção sair da sua faixa.</li></ul>
<p class="ex"><a href="/simulador/">Faça a conta com o seu valor no simulador de {yp}</a>.</p></section>'''

    a, b, c = teste['ipca'], teste['selic'], teste['dolar']
    assert a[0] < a[1] and b[0] < b[1], 'the text says the survey beats "nothing changes" for inflation and for the Selic'
    dolar_txt = ('No dólar, não: supor que a cotação ficaria parada errou um pouco menos do que a projeção.' if c[1] < c[0] else 'No dólar, a vantagem é pequena.')
    lt = ''.join(f'<tr><th scope="row">{NOMES[k]}</th><td>{pts(teste[k][0]) if k != "dolar" else br(teste[k][0], 1) + "%"}</td><td>{pts(teste[k][1]) if k != "dolar" else br(teste[k][1], 1) + "%"}</td></tr>' for k in NOMES)

    blocos = {
        'ipca': f'O IPCA veio acima do projetado em {acima["ipca"]} de {n["ipca"]} anos. A maior distância foi em {maior["ipca"]}: projeção de {num(ip[maior["ipca"]][0], "ipca")}, resultado de {num(ip[maior["ipca"]][1], "ipca")}.',
        'selic': f'A projeção acertou em cheio {len(certos)} vez, em {certos[0]}. Em {longe_s} de {n["selic"]} anos, errou por mais de 2 pontos.' if len(certos) == 1 else f'Em {longe_s} de {n["selic"]} anos, a projeção errou por mais de 2 pontos.',
        'dolar': f'Em {longe_d} de {n["dolar"]} anos, o dólar terminou a mais de 10% de distância do projetado, ora para cima, ora para baixo.'}
    graf = ''.join(f'<div class="pq"><h3>{NOMES[k]}</h3><p>{blocos[k]}</p>{grafico(S[k], k, False)}{grafico(S[k], k, True)}'
                   f'<details class="um"><summary>{NOMES[k]}, ano a ano{"" if k == "dolar" else ", em pontos"}</summary>{tabela(S[k], k)}</details></div>' for k in NOMES)

    faq = [('O Boletim Focus acerta a inflação?', f'Raramente em cheio. De {y0} a {max(ip)}, o erro típico foi de {pts(tip["ipca"])}, e o IPCA veio acima do projetado em {acima["ipca"]} de {n["ipca"]} anos.'),
           ('O Boletim Focus acerta a Selic?', f'O erro típico de um ano para o outro foi de {pts(tip["selic"])}, de {y0} a {max(se)}.' + (f' Só em {certos[0]} a projeção bateu com o resultado.' if len(certos) == 1 else '')),
           ('O Boletim Focus acerta o dólar?', f'É a projeção mais difícil. O erro típico foi de {br(tip["dolar"], 0)}%, e em {longe_d} de {n["dolar"]} anos passou de 10%.'),
           ('Então a projeção não serve?', 'Serve como ponto de partida. Na inflação e na Selic, ela erra menos do que supor que tudo fica igual. O cuidado é não tratar o número como certeza.')]
    cit = ['https://www.bcb.gov.br/publicacoes/focus', SGS.format(13522), SGS.format(3696), SGS.format(3698)]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'pt-BR', 'isPartOf': {'@id': SITE + '#website'},
         'publisher': pecas.ORG, 'breadcrumb': {'@id': url + '#crumbs'}, 'dateModified': dv.z(now), 'about': 'Boletim Focus, IPCA, Selic, dólar', 'citation': cit},
        pecas.crumbs_ld(url, trail),
        {'@type': 'Dataset', '@id': url + '#dataset', 'name': f'Placar do Focus: projeções e resultados, {y0} a {y1}', 'url': url, 'inLanguage': 'pt-BR',
         'description': 'Mediana das projeções do Boletim Focus para o ano seguinte, na última leitura de dezembro, comparada com o IPCA, a Selic e o dólar de cada ano. Elaborado pelo NowHawk com dados do Banco Central do Brasil.',
         'creator': pecas.ORG, 'license': pecas.ODBL, 'isBasedOn': cit, 'temporalCoverage': f'{y0}/{y1}', 'spatialCoverage': 'Brasil', 'isAccessibleForFree': True,
         'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'{SITE}data/{SLUG}.csv'}]},
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': 'pt-BR', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in faq]}]}
    html = f'''{dv.crumbs(trail)}
<h1>Placar do Focus.</h1>
<p class="lead">No fim de cada ano, o mercado projeta a inflação, a Selic e o dólar do ano seguinte. Comparamos cada projeção, desde {y0}, com o que aconteceu.</p>
<div class="big3 tres"><div><b>{br(tip["ipca"], 2)}</b><span>ponto de erro típico na inflação</span></div><div><b>{br(tip["selic"], 2)}</b><span>pontos de erro típico na Selic</span></div><div><b>{br(tip["dolar"], 0)}%</b><span>de erro típico no dólar</span></div></div>
<p class="src2">Erro típico: em metade dos anos o erro foi menor do que isso; na outra metade, maior.</p>
<section class="sec" aria-labelledby="f-t"><h2 id="f-t">O placar de {y1}</h2>
<p>Estas eram as projeções em {dv.dmy(date.fromisoformat(fim["coleta"]))}.</p>
<table class="tbl pl"><thead><tr><th scope="col">Para {y1}</th><th scope="col">Projeção</th><th scope="col">Resultado</th><th scope="col">Diferença</th></tr></thead><tbody>{l26}</tbody></table>
<p class="src2">Na inflação e na Selic, a diferença é em pontos. No dólar, em %.</p></section>
<section class="sec" aria-labelledby="h-t"><h2 id="h-t">Ano a ano, desde {y0}</h2>
<p>A linha é a projeção. Cada coluna mostra quanto o resultado se afastou dela.</p>
<ul class="leg" aria-hidden="true"><li><i></i>Resultado acima da projeção</li><li class="b"><i></i>Resultado abaixo</li></ul>
{graf}</section>
<section class="sec" aria-labelledby="v-t"><h2 id="v-t">Projetar é melhor do que repetir?</h2>
<p>Um teste simples para qualquer projeção: ela erra menos do que supor que nada muda? Na inflação e na Selic, sim. {dolar_txt}</p>
<table class="tbl pl q"><thead><tr><th scope="col">Erro médio, 2003 a 2025</th><th scope="col">Projeção do mercado</th><th scope="col">Supor que nada muda</th></tr></thead><tbody>{lt}</tbody></table></section>
{prox}
<section class="sec" aria-labelledby="m-t"><h2 id="m-t">Como fizemos a conta</h2>
<ul class="chg"><li><b>Projeção:</b> a mediana do Boletim Focus para o ano seguinte, na última leitura de dezembro.</li>
<li><b>Resultado:</b> o IPCA do ano, a meta da Selic em 31 de dezembro e o dólar de venda (Ptax).</li>
<li><b>Dólar:</b> até a projeção para 2021, vale a cotação do último dia do ano. Da projeção para 2022 em diante, vale a média de dezembro, porque <a href="{REGRA}" target="_blank" rel="noopener">o Banco Central mudou essa regra</a> em janeiro de 2021.</li>
<li><b>Supor que nada muda:</b> repetir o IPCA e a Selic do ano anterior e o dólar do último dia dele.</li>
<li><b>O que o placar não diz:</b> que o mercado trabalhou mal. Cada projeção usa o que se sabia naquele dia.</li></ul>
<p class="src2">Fontes: <a href="{cit[0]}" target="_blank" rel="noopener">pesquisa Focus</a> e séries <a href="{esc(cit[1])}" target="_blank" rel="noopener">13522</a>, 432, <a href="{esc(cit[2])}" target="_blank" rel="noopener">3696</a> e <a href="{esc(cit[3])}" target="_blank" rel="noopener">3698</a> do Banco Central. Conta do NowHawk. {dv.FOCUS_LIC}</p></section>
<section class="sec" aria-labelledby="u-t"><h2 id="u-t">Use os dados</h2>
<p>A tabela completa é aberta. Ao usar, cite “NowHawk, Placar do Focus, com dados do Banco Central” e o endereço desta página.</p>
<ul class="duas"><li><a href="/data/{SLUG}.csv" download>Baixar a tabela (CSV)</a></li></ul></section>
<section class="sec qa" aria-labelledby="qa-t"><h2 id="qa-t">Perguntas</h2>
{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>' for q, t in faq)}</section>
<p class="note">Informação e análise, não recomendação de investimento. Veja também <a href="/expectativas/">o que o mercado espera hoje</a>.</p>
'''
    pecas.write(out_dir, SLUG, dv.page(title, desc, url, ld, icon_tag, html).replace('</style>', CSS + '</style>', 1))
    with open(os.path.join(out_dir, 'data', SLUG + '.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['ano', 'indicador', 'unidade', 'data_da_projecao', 'projecao', 'resultado', 'diferenca', 'unidade_da_diferenca'])
        v = lambda x, c: '' if x is None else f'{x:.{c}f}'.replace('.', ',')
        for y in sorted(A):
            for k in NOMES:
                p, r = A[y][k]
                w.writerow([y, 'IPCA' if k == 'ipca' else NOMES[k], 'R$' if k == 'dolar' else '%', A[y]['coleta'], v(p, 4), v(r, 4), v(None if r is None else erro(k, p, r), 2), '%' if k == 'dolar' else 'pontos percentuais'])
    return url
