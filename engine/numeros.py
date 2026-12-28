"""NowHawk numbers collector.

Reads only official open data and writes data/numeros.json, which the site is built from: Selic target and commercial
dollar (Banco Central do Brasil, SGS), 12-month IPCA (IBGE, Sidra) and the Boletim Focus medians (Banco Central do
Brasil, open data under the ODbL licence). It reads no news site. A source that fails keeps its last good number, so one
outage never empties the page. Standard library only.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

import feriados

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'numeros.json')
UA = 'NowHawk/2.0 (+https://nowhawk.com)'
NOW = datetime.now(timezone.utc)
MAX_BYTES = 20_000_000


def get(url, timeout=25, accept='*/*', tries=3):
    """Fetch a URL, retrying politely when a source is busy."""
    import urllib.error
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': accept, 'Cache-Control': 'no-cache'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read(MAX_BYTES + 1)  # a source that sends too much is refused, not trusted
                if len(body) > MAX_BYTES:
                    raise ValueError(f'response larger than {MAX_BYTES} bytes')
                return body
        except urllib.error.HTTPError as e:
            if e.code in (304, 429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(10 * (i + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if i < tries - 1:
                time.sleep(5 * (i + 1))
                continue
            raise


def iso(dt):
    return dt.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# ---------------------------------------------------------------- Brazil in numbers
def sgs(code, n=1):
    raw = get(f'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados/ultimos/{n}?formato=json', accept='application/json', tries=2)
    rows = json.loads(raw)
    return [{'date': r['data'], 'value': float(r['valor'])} for r in rows]


def sgs_range(code, days=20):
    a, b = (NOW - timedelta(days=days)).strftime('%d/%m/%Y'), NOW.strftime('%d/%m/%Y')
    raw = get(f'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados?formato=json&dataInicial={a}&dataFinal={b}',
              accept='application/json', tries=2)
    rows = [{'date': r['data'], 'value': float(r['valor'])} for r in json.loads(raw)]
    today = NOW.strftime('%Y%m%d')
    past = [r for r in rows if r['date'][6:] + r['date'][3:5] + r['date'][:2] <= today]
    return past or rows


def indicadores():
    out = {}
    try:
        try:
            selic = sgs(432)[-1]
        except Exception as e:
            print(f'selic (latest): {e}', file=sys.stderr)
            selic = sgs_range(432)[-1]
        d = selic['date']
        if d[6:] + d[3:5] + d[:2] > NOW.strftime('%Y%m%d'):
            d = NOW.strftime('%d/%m/%Y')  # the series lists the rate in force until the next meeting
        out['selic'] = {'label': 'Selic meta', 'value': selic['value'], 'unit': '% a.a.', 'date': d, 'source': 'Banco Central do Brasil'}
    except Exception as e:
        print(f'selic: {e}', file=sys.stderr)
    try:
        usd = sgs(1, 2)
        out['dolar'] = {'label': 'Dólar comercial', 'value': usd[-1]['value'], 'prev': usd[0]['value'] if len(usd) > 1 else None,
                        'unit': 'R$', 'date': usd[-1]['date'], 'source': 'Banco Central do Brasil'}
    except Exception as e:
        print(f'dolar: {e}', file=sys.stderr)
    try:
        rows = json.loads(get('https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2265/p/last%201', accept='application/json'))
        row = rows[1]
        period = row.get('D3C', '')  # e.g. 202611
        out['ipca12'] = {'label': 'IPCA em 12 meses', 'value': float(row['V']), 'unit': '%',
                         'date': f'01/{period[4:6]}/{period[:4]}' if len(period) == 6 else '', 'source': 'IBGE'}
    except Exception as e:
        print(f'ipca: {e}', file=sys.stderr)
    if not out:
        raise RuntimeError('no indicator could be read')
    return out


# ---------------------------------------------------------------- Market forecasts
# Boletim Focus: the Central Bank's weekly survey of market forecasts (about 100+ banks and asset managers).
FOCUS = ['IPCA', 'Selic', 'Câmbio', 'PIB Total', 'IGP-M', 'Taxa de desocupação', 'Dívida líquida do setor público', 'Resultado primário']
OLINDA = 'https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/'


def olinda(path, params):
    q = urllib.parse.urlencode(dict(params, **{'$format': 'json'}), quote_via=urllib.parse.quote)
    return json.loads(get(OLINDA + path + '?' + q, timeout=40, accept='application/json')).get('value') or []


def edicoes(dates, today):
    """[(publication day, last collection day)] of every Focus report already out, oldest first. The report that comes out
    on a Monday, or on the next working day after a holiday, uses the last collection day of the week before."""
    weeks = {}
    for d in sorted(dates):
        dd = date.fromisoformat(d)
        weeks[dd - timedelta(days=dd.weekday())] = d
    out = []
    for monday, d in sorted(weeks.items()):
        pub = monday + timedelta(days=7)
        while pub.weekday() >= 5 or pub in feriados.no_send_days(pub.year) - {date(pub.year, 12, 24), date(pub.year, 12, 31)}:
            pub += timedelta(days=1)
        if pub <= today:
            out.append((pub, d))
    return out


def expectativas():
    """Median forecasts from the Boletim Focus. Public OData API of the Banco Central do Brasil, no key."""
    since = (NOW - timedelta(days=45)).strftime('%Y-%m-%d')
    flt = ' or '.join(f"Indicador eq '{n}'" for n in FOCUS)
    rows = olinda('ExpectativasMercadoAnuais', {
        '$filter': f"baseCalculo eq 0 and Data ge '{since}' and ({flt})",
        '$select': 'Indicador,IndicadorDetalhe,Data,DataReferencia,Mediana,numeroRespondentes', '$top': '6000'})
    rows = [r for r in rows if not r.get('IndicadorDetalhe') and r.get('Mediana') is not None]
    if not rows:
        raise RuntimeError('no Focus data')
    dates = sorted({r['Data'] for r in rows})
    eds = edicoes(dates, NOW.astimezone(timezone(timedelta(hours=-3))).date())
    last = eds[-1][1]
    prev = eds[-5][1] if len(eds) > 4 else eds[0][1]  # four reports before
    y0 = NOW.year + (1 if NOW.month >= 11 else 0)
    years = [str(y) for y in (y0, y0 + 1, y0 + 2)]
    anuais = {}
    for r in rows:
        if r['DataReferencia'] not in years or r['Data'] not in (last, prev):
            continue
        cell = anuais.setdefault(r['Indicador'], {}).setdefault(r['DataReferencia'], {})
        if r['Data'] == last:
            cell['m'], cell['n'] = round(float(r['Mediana']), 4), int(r.get('numeroRespondentes') or 0)
        else:
            cell['prev'] = round(float(r['Mediana']), 4)
    selic = olinda('ExpectativasMercadoSelic', {'$filter': f"baseCalculo eq 0 and Data eq '{last}'",
                                                '$select': 'Reuniao,Mediana,numeroRespondentes', '$top': '40'})
    def key(r):
        m = re.match(r'R(\d+)/(\d{4})', r.get('Reuniao') or '')
        return (int(m.group(2)), int(m.group(1))) if m else (9999, 99)
    reunioes = [{'reuniao': r['Reuniao'], 'm': round(float(r['Mediana']), 4), 'n': int(r.get('numeroRespondentes') or 0)}
                for r in sorted(selic, key=key) if r.get('Mediana') is not None][:8]
    return {'date': last, 'prev_date': prev, 'years': years, 'anuais': anuais, 'selic_reunioes': reunioes,
            'source': 'Banco Central do Brasil, Boletim Focus', 'url': 'https://www.bcb.gov.br/publicacoes/focus',
            'license': 'ODbL 1.0, https://opendatacommons.org/licenses/odbl/1-0/'}


# ---------------------------------------------------------------- Main
def main():
    try:
        with open(OUT, encoding='utf-8') as f:
            last = json.load(f)
    except (OSError, ValueError):
        last = {}
    data = {'updated': iso(NOW), 'status': {}}
    for name, fn in (('indicadores', indicadores), ('expectativas', expectativas)):
        try:
            value = fn()
            if not value:
                raise RuntimeError('empty result')
            if name == 'indicadores':  # one series failing keeps its last number
                for k, v in (last.get('indicadores') or {}).items():
                    value.setdefault(k, v)
            data[name] = value
            data['status'][name] = {'ok': True, 'at': iso(NOW)}
        except Exception as e:  # keep the last good data for this source
            data[name] = last.get(name, {})
            prev = (last.get('status') or {}).get(name, {})
            data['status'][name] = {'ok': False, 'at': prev.get('at'), 'error': str(e)[:200]}
            print(f'{name}: {e}', file=sys.stderr)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f'numeros {data["updated"]}: {sum(s["ok"] for s in data["status"].values())}/2 sources ok')


if __name__ == '__main__':
    main()
