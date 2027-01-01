"""/simulador/: the reader types one amount and sees what the year ahead may cost, with the market forecast and with the size
of the errors it has made since 2002.

Forecast: the latest Focus reading in data/focus. Errors: the same table as /placar-do-focus/. All the charts and rates are
ready in the page; assets/simulador.js only multiplies them by the amount typed, in the reader's own browser."""
import json
import statistics as st
from datetime import date, datetime, timezone

import divulgacoes as dv
import pecas
import placar
from pages import SITE, br, esc

SLUG = 'simulador'
ORDEM = ('dolar', 'selic', 'ipca')
FOCO = {'ipca': 'IPCA', 'selic': 'Selic', 'dolar': 'Câmbio'}
BOTAO = {'dolar': 'Dólar', 'selic': 'Juros', 'ipca': 'Inflação'}
PADRAO = {'dolar': 100000, 'selic': 1000000, 'ipca': 20000}

CSS = """
.sim{margin:34px 0 0;padding:30px 32px 28px;border-radius:22px;background:var(--co);color:#fff}
.sim fieldset{border:0;margin:0;padding:0;min-width:0}
.sg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.sg label{position:relative;display:flex;align-items:center;justify-content:center;min-height:48px;border:1px solid #8E9DE8;border-radius:999px;font-weight:600;font-size:16px;cursor:pointer}
.sg input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
.sg label:hover{background:var(--co2)}.sg label:has(:checked){background:#fff;border-color:#fff;color:var(--co)}
.sg label:has(:focus-visible){outline:2px solid var(--sig);outline-offset:3px}
.cf{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:0 44px;margin:28px 0 0}
.cf .lb{display:flex;align-items:flex-end;min-height:48px;font-weight:600;font-size:17px;line-height:1.4}
.cx{display:flex;align-items:center;margin:12px 0 0;padding:0 18px;border-radius:14px;background:#fff;color:var(--ink)}
.cx span{flex:none;margin-right:8px;font-size:18px;color:var(--mute)}
.cx input{flex:1;width:100%;min-width:0;height:60px;padding:0;border:0;background:none;color:var(--ink);font:600 23px var(--sans);font-variant-numeric:tabular-nums;outline:0;caret-color:var(--co)}
.cx:focus-within{outline:2px solid var(--sig);outline-offset:3px}
.hj{margin:14px 0 0;font-size:15px;line-height:1.5;color:var(--pale)}
.rs .cp{display:flex;align-items:flex-end;min-height:48px;margin:0;line-height:1.4;color:var(--pale)}
.rs output{display:block;margin:6px 0 0;font:400 72px/1 var(--serif);letter-spacing:-.015em;white-space:nowrap}
.rs output[data-l="2"]{font-size:58px;line-height:72px}.rs output[data-l="3"]{font-size:45px;line-height:72px}
.rs .fx{margin:14px 0 0;line-height:1.5}
.an{margin:30px 0 0;padding:28px 0 0;border-top:1px solid #6478DF}
.an h2{font:400 31px/1.12 var(--serif);margin:0}.an .ar{margin:6px 0 0;color:var(--pale)}.an .ar b{color:#fff;font-weight:600}
.en{display:block;width:100%;height:auto;margin:16px 0 0;overflow:visible}.en[hidden]{display:none}.en.cel{display:none}
.en{cursor:pointer}.en text{font:500 13.5px var(--sans);fill:#fff}.en .d{fill:var(--pale)}.en .on{fill:var(--sig);stroke:#fff;stroke-width:2;transition:transform .28s cubic-bezier(.16,1,.3,1)}
.rg{position:relative;height:60px;margin:-22px 0 0}.rg input{-webkit-appearance:none;appearance:none;position:relative;display:block;width:calc(100% - 4.4692% + 30px);height:44px;margin:0 calc(2.2346% - 15px);background:none;cursor:grab;touch-action:pan-y}.rg input:active{cursor:grabbing}
.rg input::-webkit-slider-runnable-track{height:44px;background:none}.rg input::-moz-range-track{height:44px;background:none}
.rg input::-webkit-slider-thumb{-webkit-appearance:none;width:30px;height:30px;margin-top:7px;border-radius:50%;border:3px solid #fff;background:var(--sig);box-sizing:border-box}
.rg input::-moz-range-thumb{width:30px;height:30px;border-radius:50%;border:3px solid #fff;background:var(--sig);box-sizing:border-box}
.rg input:focus-visible{outline:0}.rg input:focus-visible::-webkit-slider-thumb{outline:2px solid #fff;outline-offset:3px}.rg input:focus-visible::-moz-range-thumb{outline:2px solid #fff;outline-offset:3px}
.an .le{margin:13px 0 0;font-size:15px;line-height:1.5;color:var(--pale)}
.ev{display:flex;flex-wrap:wrap;align-items:center;gap:10px 20px;margin:24px 0 0}
.ev button{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 26px;border:0;border-radius:999px;background:#fff;color:var(--co);font:600 17px var(--sans);cursor:pointer}
.ev button[hidden]{display:none}.ev button:hover{background:var(--pale)}.ev p{margin:0;font-size:15px;color:#fff}
.so{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.pr td:last-child{white-space:normal}.pr th small{white-space:nowrap}.pr td,.pr th{vertical-align:top}.nw{white-space:nowrap}
@media(max-width:700px){
.sim{margin:28px 0 0;padding:22px 20px 24px}.cf{grid-template-columns:minmax(0,1fr);margin-top:24px}.cf .lb{min-height:0}
.rs{margin-top:26px}.rs .cp{min-height:0}.rs output{font-size:60px}.rs output[data-l="2"]{font-size:46px;line-height:60px}.rs output[data-l="3"]{font-size:36px;line-height:60px}
.an{margin-top:26px;padding-top:24px}.an h2{font-size:28px}.en.pc text{font-size:17px}.ev button{width:100%}
}
@media(max-width:559px){.en.pc{display:none}.en.cel{display:block}.en.cel[hidden]{display:none}.gz{max-width:372px}.rg input{margin:0 calc(5.1613% - 15px);width:calc(100% - 10.3226% + 30px)}}
@media(max-width:620px){.pr th,.pr td{padding:12px 9px;font-size:15.5px}.pr thead th{font-size:13.5px}.pr thead th:last-child{width:36%}}
@media(max-width:350px){.pr th,.pr td{padding:11px 7px;font-size:14px}.pr thead th{font-size:12.5px}.sim{padding:20px 16px 22px}.sg{gap:6px}.sg label{font-size:15px}.rs output{font-size:52px}.rs output[data-l="2"]{font-size:38px}.rs output[data-l="3"]{font-size:29px}}
@media(prefers-reduced-motion:reduce){.en .on{transition:none}}
"""


def taxa(v, k):
    return f'R$ {br(v, 2)}' if k == 'dolar' else f'{br(v, 2)}%'


def conta(x, t, k):
    """What the amount becomes at the rate: dollars into reais, one year of interest, a contract after the adjustment."""
    return x * t if k == 'dolar' else x * t / 100 if k == 'selic' else x * (1 + t / 100)


def reais(v):
    return 'R$ ' + f'{v:,.0f}'.replace(',', '.')


def enxame(t, cel):
    """One dot for each past year, placed at the rate the forecast would turn into with the error of that year."""
    W, r, lado = (310, 5, 16) if cel else (716, 6.5, 16)
    vs = list(t['anos'].values()) + [t['lo'], t['hi']]
    a, b = min(vs), max(vs)
    X = lambda v: lado + (v - a) / (b - a) * (W - 2 * lado)
    postos, o = [], ''
    for y, v in sorted(t['anos'].items(), key=lambda i: abs(i[1] - t['m'])):
        x, c = X(v), -r - 21
        while any((x - px) ** 2 + (c - pc) ** 2 < (2 * r + 1.5) ** 2 for px, pc, _ in postos):
            c -= 1
        postos.append((x, c, y))
    base = max(round(36 - min(c for _, c, _ in postos)), 84)  # the drawing ends at the axis and grows with the tallest pile of years
    postos = [(x, c + base, y) for x, c, y in postos]
    for x, c, y in sorted(postos, key=lambda p: p[2]):
        o += f'<circle class="d" data-y="{y}" data-p="{(x - lado) / (W - 2 * lado) * 1000:.0f}" cx="{x:.1f}" cy="{c:.1f}" r="{r}"/>'
    ax, ac = next((x, c) for x, c, y in postos if y == t['ano'])
    lx, hx, mx = X(t['lo']), X(t['hi']), X(t['m'])
    pt = min(max(mx, 62), W - 62)
    return (f'<svg class="en {"cel" if cel else "pc"}" data-k="{t["k"]}" viewBox="0 0 {W} {base}" aria-hidden="true"{"" if t["k"] == ORDEM[0] else " hidden"}>'
            f'<line x1="0" x2="{W}" y1="{base}" y2="{base}" stroke="#8E9DE8" stroke-width="2"/>'
            f'<line x1="{lx:.1f}" x2="{hx:.1f}" y1="{base}" y2="{base}" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
            f'<line x1="{mx:.1f}" x2="{mx:.1f}" y1="20" y2="{base}" stroke="#fff" stroke-width="1.5"/>'
            f'<text x="{pt:.1f}" y="13" text-anchor="middle">projeção {taxa(t["m"], t["k"])}</text>{o}'
            f'<text x="{max(lx, 24):.1f}" y="{base + (33 if cel else 36)}" text-anchor="middle">{taxa(t["lo"], t["k"])}</text><text x="{hx:.1f}" y="{base + (33 if cel else 36)}" text-anchor="middle">{taxa(t["hi"], t["k"])}</text>'
            f'<circle class="on" r="{r + 2.5}" style="transform:translate({ax:.1f}px,{ac:.1f}px)"/></svg>')


def temas(focus_last, data):
    """The three amounts: forecast, usual error, today's rate and the forecast as it would be with the error of each past year."""
    d, A, S, _ = placar.series()
    yp = str(max(A) + 1)
    ind = data.get('indicadores') or {}
    if not focus_last or yp not in (focus_last.get('years') or []):
        raise ValueError(f'no Focus forecast for {yp}')
    T = {}
    for k in ORDEM:
        m = round(focus_last['anuais'][FOCO[k]][yp]['m'], 2)
        cru = focus_last['anuais'][FOCO[k]][yp]['m']
        tip = st.median(abs(v[2]) for v in S[k].values())
        lo, hi = ((cru * (1 - tip / 100), cru * (1 + tip / 100)) if k == 'dolar' else (cru - tip, cru + tip))
        anos = {y: round(m * (1 + v[2] / 100) if k == 'dolar' else m + v[2], 2) for y, v in S[k].items()}
        h = ind[{'dolar': 'dolar', 'selic': 'selic', 'ipca': 'ipca12'}[k]]
        T[k] = {'k': k, 'm': m, 'lo': round(lo, 2), 'hi': round(hi, 2), 'h': round(h['value'], 2), 'hd': h['date'], 'anos': anos, 'ano': max(anos), 'v': PADRAO[k]}
    return yp, T, min(A)


def textos(yp, T):
    """Labels of each amount. {t} is a rate and {r} an amount in reais, written by the page or by the script."""
    ms = date(int(T['ipca']['hd'][6:]), int(T['ipca']['hd'][3:5]), 1)
    return {
        'dolar': {'lb': 'Compra ou venda em dólar', 'px': 'US$', 'cp': f'Em dezembro de {yp}, com o dólar na projeção do mercado, {{t}}',
                  'hj': f'Pelo dólar de {T["dolar"]["hd"][:5]}, {{t}}, daria {{r}}.', 'ar': 'Daria {r}, com o dólar a {t}.', 'ev': f'{{v}} em dezembro de {yp}'},
        'selic': {'lb': 'Dívida que acompanha a Selic', 'px': 'R$', 'cp': f'Juros de 1 ano, com a Selic na projeção para o fim de {yp}, {{t}}',
                  'hj': 'Pela Selic de hoje, {t}, daria {r}. Sem a taxa que o banco soma.', 'ar': 'Daria {r} de juros, com a Selic a {t}.', 'ev': f'Juros de 1 ano sobre {{v}}, com a Selic do fim de {yp}'},
        'ipca': {'lb': 'Contrato reajustado pelo IPCA', 'px': 'R$', 'cp': f'Valor depois do reajuste, com a inflação na projeção para {yp}, {{t}}',
                 'hj': f'Pela inflação de 12 meses até {pecas.MESES[ms.month - 1]}, {{t}}, daria {{r}}.', 'ar': 'Daria {r}, com inflação de {t}.', 'ev': f'Contrato de {{v}} depois do IPCA de {yp}'}}


def nb(s):
    return s.replace('R$ ', 'R$\u00a0').replace('US$ ', 'US$\u00a0')


def build(out_dir, icon_tag, today, focus_last, data):
    yp, T, y0 = temas(focus_last, data)
    X = textos(yp, T)
    url = f'{SITE}{SLUG}/'
    now = datetime.now(timezone.utc)
    fd = dv.dmy(date.fromisoformat(focus_last['publicado']))
    title = f'Simulador de {yp}: dólar, juros e inflação | NowHawk'
    desc = (f'Digite o seu valor e veja quanto dólar, Selic e IPCA podem custar ao seu negócio em {yp}, com a projeção do mercado e o erro típico dela desde {y0}.')
    trail = [('Início', SITE), (f'Simulador de {yp}', url)]

    k = ORDEM[0]
    t, x = T[k], X[k]
    c = lambda q, v: nb(reais(conta(T[q]['v'], v, q)))
    troca = lambda s, q, v: esc(nb(s.replace('{t}', taxa(v, q)).replace('{r}', reais(conta(T[q]['v'], v, q)))))
    radios = ''.join(f'<label><input type="radio" name="tema" value="{q}"{" checked" if q == k else ""}>{BOTAO[q]}</label>' for q in ORDEM)
    vs = list(t['anos'].values()) + [t['lo'], t['hi']]
    pos0 = round((t['anos'][t['ano']] - min(vs)) / (max(vs) - min(vs)) * 1000)
    svg = ''.join(enxame(T[q], False) + enxame(T[q], True) for q in ORDEM)
    jd = {'yp': yp, 'url': url, 'temas': {q: {**{a: T[q][a] for a in ('m', 'lo', 'hi', 'h', 'v', 'anos')}, **X[q]} for q in ORDEM}}
    jd_txt = json.dumps(jd, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

    exemplos = {'dolar': ('US$ 100 mil', 'em dezembro'), 'selic': ('Dívida de R$ 1 milhão', 'juros de 1 ano'), 'ipca': ('Contrato de R$ 20 mil', 'já reajustado')}
    linhas = ''.join(f'<tr><th scope="row">{nb(exemplos[q][0])}<small>{exemplos[q][1]}</small></th><td>{c(q, T[q]["m"])}</td><td><span class="nw">{c(q, T[q]["lo"])}</span> a <span class="nw">{c(q, T[q]["hi"])}</span></td></tr>' for q in ORDEM)

    faq = [('De onde vêm as projeções?', f'Do Boletim Focus, a pesquisa semanal do Banco Central com o mercado. Usamos o número do meio das respostas para {yp}. A página muda quando o Focus muda, toda segunda.'),
           ('O que é o erro típico?', f'A distância entre a projeção e o resultado que dividiu os anos desde {y0} ao meio: em metade deles o erro foi menor, na outra metade, maior. Não é garantia nem limite.'),
           ('O que é cada ponto do gráfico?', f'Um ano. Pegamos o erro que a projeção teve naquele ano e aplicamos à projeção de {yp}. A conta completa está no Placar do Focus.'),
           ('O site guarda o valor que eu digito?', 'Não. A conta é feita no seu aparelho. O NowHawk não recebe nem guarda o valor.')]
    faq_h = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a).replace("Placar do Focus.", chr(60) + "a href=" + chr(34) + "/placar-do-focus/" + chr(34) + chr(62) + "Placar do Focus" + chr(60) + "/a" + chr(62) + ".")}</p></details>' for q, a in faq)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'pt-BR', 'isPartOf': {'@id': SITE + '#website'},
         'publisher': pecas.ORG, 'breadcrumb': {'@id': url + '#crumbs'}, 'dateModified': dv.z(now), 'mainEntity': {'@id': url + '#app'}},
        {'@type': 'WebApplication', '@id': url + '#app', 'url': url, 'name': f'Simulador de {yp}', 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'inLanguage': 'pt-BR',
         'description': f'Calcula o efeito do dólar, da Selic e do IPCA de {yp} sobre um valor digitado, com a mediana do Boletim Focus e o erro das projeções desde {y0}.',
         'isAccessibleForFree': True, 'creator': pecas.ORG, 'isBasedOn': ['https://www.bcb.gov.br/publicacoes/focus', SITE + 'placar-do-focus/']},
        pecas.crumbs_ld(url, trail),
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': 'pt-BR', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]}

    html = f'''{dv.crumbs(trail)}
<h1 class="lg">Quanto {yp} custa ao seu negócio?</h1>
<p class="lead">Digite o seu valor. A conta sai com a projeção do mercado e com o erro que ela costuma ter.</p>
<form class="sim" id="sim" novalidate autocomplete="off">
<fieldset><legend class="so">O que entra na conta</legend><div class="sg">{radios}</div></fieldset>
<div class="cf"><div><label class="lb" for="sim-v" id="sim-lb">{esc(x["lb"])}</label>
<div class="cx"><span id="sim-px" aria-hidden="true">{x["px"]}</span><input id="sim-v" type="text" inputmode="numeric" enterkeyhint="done" maxlength="20" value="{t["v"]:,}" aria-describedby="sim-hj"></div>
<p class="hj" id="sim-hj">{troca(x["hj"], k, t["h"])}</p></div>
<div class="rs"><p class="cp" id="sim-cp">{troca(x["cp"], k, t["m"])}</p><output id="sim-r" for="sim-v">{c(k, t["m"])}</output>
<p class="fx" id="sim-fx">Com o erro típico, de {c(k, t["lo"])} a {c(k, t["hi"])}.</p></div></div>
<div class="an"><h2>E se a projeção errar como em <span id="sim-y">{t["ano"]}</span>?</h2>
<p class="ar" id="sim-ar">{troca(x["ar"], k, t["anos"][t["ano"]])}</p>
<div class="gz">{svg}
<div class="rg"><label class="so" for="sim-a">Resultado com o erro de cada ano, do menor ao maior</label><input id="sim-a" type="range" min="0" max="1000" step="1" value="{pos0}"></div></div>
<p class="le">Cada ponto é um ano desde {y0}, e a faixa branca é o erro típico. Arraste o círculo para trocar o ano.</p></div>
<div class="ev"><button type="button" id="sim-ev" hidden>Copiar a conta</button><p id="sim-ok" role="status"></p></div>
<noscript><p class="hj">Para digitar o seu valor, ative o JavaScript do navegador.</p></noscript>
<p class="so" id="sim-voz" aria-live="polite"></p>
</form>
<script type="application/json" id="sim-d">{jd_txt}</script>
<p class="src2">Projeções do <a href="/boletim-focus/">Boletim Focus</a> de {fd}, do Banco Central. O valor digitado fica no seu aparelho.</p>
<section class="sec" aria-labelledby="p-t"><h2 id="p-t">Contas prontas</h2>
<table class="tbl pr" style="margin-top:20px"><thead><tr><th scope="col">Para {yp}</th><th scope="col">Projeção</th><th scope="col">Faixa</th></tr></thead><tbody>{linhas}</tbody></table>
<p class="src2">A faixa soma e subtrai o erro típico da projeção.</p></section>
<section class="sec" aria-labelledby="n-t"><h2 id="n-t">O que fica de fora</h2>
<ul class="chg"><li><b>No dólar:</b> IOF, tarifas e proteção cambial já contratada.</li>
<li><b>Nos juros:</b> a taxa que o banco soma à Selic, as parcelas já pagas e o CDI, que anda perto da Selic, mas não é igual.</li>
<li><b>No contrato:</b> outro índice, teto de reajuste e negociação.</li></ul></section>
<section class="sec qa" aria-labelledby="qa-t"><h2 id="qa-t">Perguntas</h2>
{faq_h}</section>
<p class="note">Informação e análise, não recomendação de investimento. {dv.FOCUS_LIC}</p>
'''
    html = html.replace(f'value="{t["v"]:,}"', 'value="' + f'{t["v"]:,}'.replace(',', '.') + '"')
    p = dv.page(title, desc, url, ld, icon_tag, html).replace('</style>', CSS + '</style>', 1)
    pecas.write(out_dir, SLUG, p.replace('</head>', '<script src="/assets/simulador.js" defer></script>\n</head>', 1))
    return url
