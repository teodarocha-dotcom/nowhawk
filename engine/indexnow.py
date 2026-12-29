"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver and others) that
NowHawk's pages changed, right after a deploy, including the dated pages that are new today. Bing's index also feeds
answers in ChatGPT search and Copilot.

Pings on every push and once a day on scheduled runs. Standard library only.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

HOST = 'nowhawk.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = open(os.path.join(ROOT, 'engine', 'indexnow.key')).read().strip()
URLS = [f'https://{HOST}/{p}' for p in ('', 'en/', 'es/', 'llms.txt', 'llms-full.txt')]
URLS += [f'https://{HOST}/{p}/' for p in ('morning-brief', 'setores', 'setores/agro', 'setores/energia', 'setores/financas', 'setores/industria', 'setores/publico',
                                          'setores/varejo', 'indicadores', 'expectativas', 'copom', 'agenda', 'boletim-focus', 'ipca', 'seu-site', 'calendario-economico',
                                          'calendario-ipca-2027', 'calendario-copom-2027', 'reforma-tributaria-2027', 'imprensa', 'termos', 'privacidade', 'metodo', 'correcoes',
                                          'quem-faz', 'videos', 'artigos')]
# pages that left the site in December 2026: the engines come back, find a 404 or a redirect and drop the old text
if datetime.now(timezone.utc).strftime('%Y-%m-%d') < '2027-02-01':
    URLS += [f'https://{HOST}/{p}/' for p in ('conjuntura', 'conjuntura/2026-12-19', 'conjuntura/2026-12-20', 'conjuntura/2026-12-21', 'conjuntura/2026-12-22',
                                              'conjuntura/2026-12-23', 'conjuntura/2026-12-24', 'conjuntura/2026-12-25', 'conjuntura/2026-12-26', 'conjuntura/2026-12-27',
                                              'conjuntura/2026-12-28', 'termometro', 'radar-executivo', 'exemplo', 'en/big-picture', 'setores/saude', 'setores/tecnologia', 'setores/midia',
                                              'videos/carro-flex-ou-eletrico-qual-polui-mais')]
try:  # dated pages that are new or changed today, listed by monta.py
    URLS += [u for u in json.load(open(os.path.join(os.environ.get('RUNNER_TEMP') or '/tmp', 'nowhawk-fresh.json')))
             if u.startswith(f'https://{HOST}/') and u not in URLS]
except (OSError, ValueError):
    pass

event = os.environ.get('GITHUB_EVENT_NAME', 'manual')
now = datetime.now(timezone.utc)
if event != 'schedule':  # the site itself changed: send every page of the sitemap, so no search engine keeps an old text
    try:
        mapa = open(os.path.join(ROOT, '_site', 'sitemap.xml'), encoding='utf-8').read()
        URLS += [u for u in re.findall(r'<loc>([^<]+)</loc>', mapa) if u.startswith(f'https://{HOST}/') and u not in URLS]
    except OSError:
        pass
if event == 'schedule' and now.hour < 21:  # the last run of the day
    print('IndexNow: skipped on this scheduled run')
    sys.exit(0)

body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': URLS}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, method='POST',
                             headers={'Content-Type': 'application/json; charset=utf-8',
                                      'User-Agent': 'NowHawk/2.0 (+https://nowhawk.com)'})
try:
    with urllib.request.urlopen(req, timeout=20) as r:
        print('IndexNow:', r.status, len(URLS), 'enderecos')
except urllib.error.HTTPError as e:
    print('IndexNow:', e.code, e.read()[:200])
except Exception as e:  # never fail the deploy over a ping
    print('IndexNow error:', e)
