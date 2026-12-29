"""Writes the whole site into a folder, from the official numbers in data/ and the approved texts in engine/.

Usage: python3 engine/monta.py _site
Runs in GitHub Actions after numeros.py and historico.py. If a page cannot be built, the run stops and the site on air
stays as it is. Standard library only.
"""
import json
import os
import shutil
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import artigos  # noqa: E402
import divulgacoes  # noqa: E402
import edicoes  # noqa: E402
import feed  # noqa: E402
import ingles  # noqa: E402
import inicio  # noqa: E402
import pages  # noqa: E402
import pecas  # noqa: E402
import semanal  # noqa: E402
import tipografia  # noqa: E402
import videos  # noqa: E402

ROOT, SITE = pecas.ROOT, pages.SITE


def row(u, lm, freq, prio, alts=None):
    a = ''
    if alts:
        nomes = ('pt-BR', 'en', 'es')
        a = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{x}"/>' for h, x in zip(nomes, alts)) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{alts[0]}"/>'
    return (f'<url><loc>{u}</loc>' + (f'<lastmod>{lm}</lastmod>' if lm else '') + f'<changefreq>{freq}</changefreq><priority>{prio}</priority>{a}</url>')


def main(out):
    data = json.load(open(os.path.join(ROOT, 'data', 'numeros.json'), encoding='utf-8'))
    os.makedirs(os.path.join(out, 'data'), exist_ok=True)
    os.makedirs(os.path.join(out, '.well-known'), exist_ok=True)
    shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(out, 'assets'), dirs_exist_ok=True)
    chave = open(os.path.join(ROOT, 'engine', 'indexnow.key')).read().strip() + '.txt'
    for f in ('robots.txt', '404.html', chave, '.well-known/security.txt'):
        shutil.copy(os.path.join(ROOT, f), os.path.join(out, f))
    shutil.copy(os.path.join(ROOT, 'data', 'numeros.json'), os.path.join(out, 'data', 'numeros.json'))

    inicio.build(out, data)
    home = open(os.path.join(out, 'index.html'), encoding='utf-8').read()
    icon, mark = pecas.brand(home)
    pecas.brand_mark[0] = mark
    day = data['updated']
    homes = (SITE, SITE + 'en/', SITE + 'es/')
    urls = ''.join(row(u, day, 'daily', p, homes) for u, p in zip(homes, ('1.0', '0.8', '0.8')))
    urls += row(pages.build_indicadores(data, out, home), day, 'daily', '0.9')
    u = pages.build_expectativas(data, out, home)
    if u:
        urls += row(u, ((data.get('expectativas') or {}).get('date') or '')[:10] or None, 'weekly', '0.9')
    fresh = []
    for mod, args in ((semanal, (out, home)), (divulgacoes, (out, home, data)), (ingles, (out, home, data)), (artigos, (out, home)), (videos, (out, home))):
        rows, fr = mod.build_all(*args)
        urls += ''.join(row(x, lm, fq, pr, alts) for x, fq, pr, lm, alts in rows)
        fresh += fr
    open(os.path.join(out, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + '</urlset>\n')
    llms = open(os.path.join(ROOT, 'llms.txt'), encoding='utf-8').read().rstrip() + '\n'
    open(os.path.join(out, 'llms.txt'), 'w', encoding='utf-8').write(llms)
    open(os.path.join(out, 'llms-full.txt'), 'w', encoding='utf-8').write(llms + numeros_txt(data) + divulgacoes.llms_extra(datetime.now(pecas.BRT).date(), data)
                                                                              + semanal.llms(edicoes.no_ar()))
    # pages that are new or changed today, for engine/indexnow.py (kept outside the published folder)
    json.dump(sorted(set(fresh)), open(os.path.join(os.environ.get('RUNNER_TEMP') or '/tmp', 'nowhawk-fresh.json'), 'w'))
    feed.build(out)
    mudou(out)
    for pasta, _, nomes in os.walk(out):
        for nome in nomes:
            if nome.endswith('.html'):
                p = os.path.join(pasta, nome)
                h = open(p, encoding='utf-8').read()
                open(p, 'w', encoding='utf-8').write(tipografia.pagina(pecas.atalho(h)))
    print('site pronto:', day)


# addresses that were on air until December 2026 and people may still have: where each one goes now
MUDOU = {'exemplo': '/morning-brief/', 'radar-executivo': '/morning-brief/', 'conjuntura': '/morning-brief/', 'termometro': '/setores/', 'bem-vindo': '/morning-brief/',
         'teste/confirmar': '/morning-brief/', 'en/big-picture': '/en/', 'setores/saude': '/setores/', 'setores/tecnologia': '/setores/', 'setores/midia': '/setores/',
         'videos/carro-flex-ou-eletrico-qual-polui-mais': '/videos/'}  # that video left YouTube


def mudou(out):
    """A short page that sends the reader on. Google reads an instant refresh as a permanent redirect."""
    for de, para in MUDOU.items():
        lang, t, a = ('en', 'This page has moved', 'Go to the new page') if de.startswith('en/') else ('pt-BR', 'Esta página mudou', 'Ir para a página nova')
        os.makedirs(os.path.join(out, de), exist_ok=True)
        with open(os.path.join(out, de, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                    f'<title>{t} | NowHawk</title><meta http-equiv="refresh" content="0; url={para}"><link rel="canonical" href="{SITE}{para[1:]}">'
                    '<style>body{margin:0;min-height:100vh;display:grid;place-content:center;gap:14px;background:#1534C9;color:#fff;font:18px/1.5 system-ui,sans-serif;text-align:center}a{color:#fff}</style></head>'
                    f'<body><p style="margin:0">{t}.</p><p style="margin:0"><a href="{para}">{a}</a></p></body></html>\n')


def numeros_txt(data):
    L = ['', '## Brazil key numbers now', '']
    for v in (data.get('indicadores') or {}).values():
        L.append(f'- {v.get("label")}: {v.get("value")} {v.get("unit", "")} ({v.get("date")}, source: {v.get("source")})')
    e = data.get('expectativas') or {}
    L += ['', f'## What the market expects (Banco Central do Brasil, Focus survey, answers up to {e.get("date")}, medians, ODbL)', '']
    for k in ('Selic', 'IPCA', 'Câmbio', 'PIB Total'):
        r = (e.get('anuais') or {}).get(k) or {}
        L.append(f'- {k}: ' + ', '.join(f'{y}: {r[y]["m"]}' for y in (e.get('years') or []) if (r.get(y) or {}).get('m') is not None))
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '_site')
