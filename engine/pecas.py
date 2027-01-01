"""Shared pieces of every page: head, top bar, closing box, footer, address and dates.

The menu, the footer and the closing box live only here, so a page that leaves the site leaves every menu at once.
Standard library only.
"""
import json
import os
import re
from datetime import datetime, timedelta, timezone

import pages
from pages import CSS, ENDERECO_LD, ENDERECO_RODAPE, SITE, esc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRT = timezone(timedelta(hours=-3))  # Brasília, no daylight saving time since 2019
MESES = pages.MESES
MESES_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
DIAS_EN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
OG = {'pt': 'og-pt-6.png', 'en': 'og-en-5.png', 'es': 'og-es-5.png'}
ODBL = 'https://opendatacommons.org/licenses/odbl/1-0/'

MENU = {
    'pt': [('/morning-brief/', 'Morning Brief'), ('/setores/', 'Setores'), ('/indicadores/', 'Números'), ('/calendario-economico/', 'Calendário'),
           ('/reforma-tributaria-2027/', 'Reforma tributária'), ('/artigos/', 'Artigos'), ('/videos/', 'Vídeos')],
    'en': [('/en/brazil-interest-rate/', 'Interest rate'), ('/en/brazil-inflation-rate/', 'Inflation'),
           ('/en/brazil-economic-forecast/', 'Forecast'), ('/en/brazil-economic-calendar/', 'Calendar')],
    'es': [('/indicadores/', 'Cifras'), ('/calendario-economico/', 'Calendario'), ('/reforma-tributaria-2027/', 'Reforma tributaria'),
           ('/artigos/', 'Artículos'), ('/videos/', 'Videos')],
}
REDES = [('https://www.youtube.com/@nowhawk', 'YouTube'), ('https://www.linkedin.com/company/nowhawk/', 'LinkedIn'),
         ('https://www.instagram.com/nowhawkintelligence/', 'Instagram')]
# footer, in three groups
RODAPE = {
    'pt': [('Números e datas', [('/indicadores/', 'Selic, dólar e IPCA'), ('/expectativas/', 'Projeções do mercado'), ('/boletim-focus/', 'Boletim Focus'), ('/simulador/', 'Simulador de 2027'),
                                ('/ipca/', 'IPCA mês a mês'), ('/copom/', 'Copom'), ('/calendario-economico/', 'Calendário econômico'),
                                ('/calendario-ipca-2027/', 'Calendário do IPCA'), ('/calendario-copom-2027/', 'Calendário do Copom'), ('/agenda/', 'Agenda da semana'), ('/reforma-tributaria-2027/', 'Reforma tributária')]),
           ('NowHawk', [('/morning-brief/', 'Morning Brief'), ('/briefing-executivo/', 'Briefing executivo'), ('/setores/', 'Setores'), ('/artigos/', 'Artigos'), ('/videos/', 'Vídeos'),
                        ('/metodo/', 'Nossos padrões'), ('/correcoes/', 'Correções'),
                        ('/quem-faz/', 'Quem faz'), ('/imprensa/', 'Imprensa'), ('mailto:contato@nowhawk.com', 'Contato')]),
           ('Jurídico', [('/termos/', 'Termos'), ('/privacidade/', 'Privacidade'), ('/privacidade/#cookies', 'Cookies')])],
    'en': [('Brazil in numbers', [('/en/brazil-interest-rate/', 'Interest rate and Copom'), ('/en/brazil-inflation-rate/', 'Inflation rate'),
                                  ('/en/brazil-economic-forecast/', 'Market forecast'), ('/en/brazil-economic-calendar/', 'Economic calendar')]),
           ('In Portuguese', [('/morning-brief/', 'Morning Brief'), ('/reforma-tributaria-2027/', 'Tax reform in 2027'), ('/artigos/', 'Articles'), ('/videos/', 'Videos'),
                              ('/metodo/', 'Our standards'), ('/correcoes/', 'Corrections'), ('/quem-faz/', 'Who makes it'), ('mailto:contato@nowhawk.com', 'Contact')]),
           ('Legal', [('/termos/', 'Terms'), ('/privacidade/', 'Privacy'), ('/privacidade/#cookies', 'Cookies')])],
    'es': [('En portugués', [('/indicadores/', 'Selic, dólar e inflación'), ('/expectativas/', 'Proyecciones'), ('/copom/', 'Copom'),
                             ('/calendario-economico/', 'Calendario económico'), ('/reforma-tributaria-2027/', 'Reforma tributaria')]),
           ('NowHawk', [('/morning-brief/', 'Morning Brief (PT)'), ('/artigos/', 'Artículos'), ('/videos/', 'Videos'), ('/metodo/', 'Nuestros criterios'), ('/correcoes/', 'Correcciones'),
                        ('/quem-faz/', 'Quién lo hace'), ('mailto:contato@nowhawk.com', 'Contacto')]),
           ('Legal', [('/termos/', 'Términos'), ('/privacidade/', 'Privacidad'), ('/privacidade/#cookies', 'Cookies')])],
}
LINGUAS = [('/', 'pt-BR', 'pt', 'Português'), ('/en/', 'en', 'en', 'English'), ('/es/', 'es', 'es', 'Español')]
TXT = {
    'pt': {'lang': 'pt-BR', 'locale': 'pt_BR', 'home': '/', 'rod': 'Rodapé', 'menu': 'Menu', 'princ': 'Principal', 'inicio': 'Início',
           'cr': '© {ano} NowHawk. Todos os direitos reservados.', 'site': 'Site criado por NeuroplianceLAB', 'sob': 'Intelligence', 'end': 'Endereço comercial'},
    'en': {'lang': 'en', 'locale': 'en_US', 'home': '/en/', 'rod': 'Footer', 'menu': 'Menu', 'princ': 'Main', 'inicio': 'Home',
           'cr': '© {ano} NowHawk. All rights reserved.', 'site': 'Site by NeuroplianceLAB', 'sob': 'Intelligence', 'end': 'Business address'},
    'es': {'lang': 'es', 'locale': 'es_LA', 'home': '/es/', 'rod': 'Pie de página', 'menu': 'Menú', 'princ': 'Principal', 'inicio': 'Inicio',
           'cr': '© {ano} NowHawk. Todos los derechos reservados.', 'site': 'Sitio creado por NeuroplianceLAB', 'sob': 'Intelligence', 'end': 'Dirección comercial'},
}

MOLDURA_CSS = open(os.path.join(ROOT, 'engine', 'modelo', 'moldura.css'), encoding='utf-8').read()
EXTRA_CSS = MOLDURA_CSS + """
p,li,dd,small,summary,.lead{text-wrap:pretty}h1,h2,h3{text-wrap:balance}
.fim{height:72px}.box .btn{margin-right:20px}.box p{margin-bottom:20px}
@media(max-width:560px){.box .btn{margin-right:0}}
.btn-co{background:var(--co);color:#fff}
.try{display:inline-flex;align-items:center;min-height:52px;font-weight:600;color:var(--co);text-underline-offset:5px}
.box .try{color:#fff;margin-left:18px}
@media(max-width:560px){.box .try{margin:6px 0 0;width:100%;justify-content:center}}
.sec{padding:48px 0 8px}.sec h2{font:400 clamp(30px,4vw,40px)/1.08 var(--serif);margin:0}.sec>p{margin:12px 0 0;max-width:55ch}
.note{margin:14px 0 0;font-size:15px;line-height:1.55;color:var(--mute);max-width:575px}.sec>p.note,.sec>p.src2{max-width:575px}
.qa details{border-top:1px solid var(--rule)}.qa details:last-child{border-bottom:1px solid var(--rule)}.qa>h2{margin-bottom:20px}
.qa summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:62px;padding:14px 0;font:400 23px/1.2 var(--serif)}.qa summary::-webkit-details-marker{display:none}
.qa summary::after{content:"+";flex:none;font:300 26px/1 var(--sans);color:var(--co);transition:transform .2s}.qa details[open] summary::after{transform:rotate(45deg)}
.qa details p{margin:0 0 24px;color:#3B4056;max-width:55ch}
@media(prefers-reduced-motion:reduce){.qa summary::after{transition:none}}
.days{list-style:none;margin:20px 0 0;padding:0}
.days li{border-top:1px solid var(--rule)}
.days a{display:block;padding:16px 0;text-decoration:none}
.days a b{display:block;font:400 24px/1.15 var(--serif);color:var(--co)}
.days a span{display:block;margin-top:6px;color:#3B4056;font-size:16px;max-width:55ch}
.days a:hover b{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
.pn{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin:36px 0 0}
.pn a{display:inline-flex;align-items:center;min-height:44px;color:var(--co);font-weight:600;text-decoration:none}
.pn a:hover{text-decoration:underline}
"""

brand_mark = ['']
brand = pages.brand

ORG = {'@type': 'Organization', '@id': SITE + '#org', 'name': 'NowHawk', 'url': SITE, 'address': ENDERECO_LD,
       'sameAs': [u for u, _ in REDES[::-1]], 'email': 'contato@nowhawk.com',
       'publishingPrinciples': SITE + 'metodo/', 'correctionsPolicy': SITE + 'correcoes/', 'actionableFeedbackPolicy': SITE + 'correcoes/',
       'founder': {'@type': 'Person', 'name': 'Tenório Rocha', 'url': SITE + 'quem-faz/'}}


# ---------------------------------------------------------------- dates
def day_short(d, lang='pt'):
    if lang == 'en':
        return f'{d.day} {MESES_EN[d.month - 1]} {d.year}'
    return f'{d.day} de {MESES[d.month - 1]} de {d.year}'


def iso_z(t):
    return t.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# ---------------------------------------------------------------- frame
# pages that belong to a menu item without living under its address
FAMILIA = {'/indicadores/': ('expectativas', 'boletim-focus', 'ipca', 'copom', 'simulador'), '/calendario-economico/': ('agenda', 'calendario-ipca-2027', 'calendario-copom-2027')}


def itens(lang, rel):
    here = '/' + rel.strip('/') + '/'
    def marca(u):
        if u == here:
            return ' aria-current="page"'
        return ' aria-current="true"' if here.startswith(u) or here.split('/')[1] in FAMILIA.get(u, ()) else ''
    return ''.join(f'<a href="{u}"{marca(u)}>{esc(n)}</a>' for u, n in MENU[lang])


def linguas(lang):
    return ''.join(f'<a href="{u}" hreflang="{hl}" lang="{hl}" data-lang="{k}"{" aria-current=true" if k == lang else ""}>{nome}</a>' for u, hl, k, nome in LINGUAS)


GLOBO = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
         '<path d="M3 12h18M12 3c2.6 2.8 3.9 5.8 3.9 9s-1.3 6.2-3.9 9c-2.6-2.8-3.9-5.8-3.9-9S9.4 5.8 12 3z"/></svg>')


def quadro_de_video(img, sizes, extra=' loading="lazy"', alt=''):
    """The cover of a video in WebP, in 3 sizes: a phone downloads the small one. The JPG stays for the link previews."""
    n = img.rsplit('.', 1)[0]
    return (f'<img src="/assets/{n}-800.webp" srcset="' + ', '.join(f'/assets/{n}-{w}.webp {w}w' for w in (480, 800, 1280))
            + f'" sizes="{sizes}" width="1280" height="720"{extra} alt="{esc(alt)}">')


PULA = {'pt': 'Pular para o conteúdo', 'en': 'Skip to the content', 'es': 'Saltar al contenido'}


def atalho(h):
    """The first Tab of the page offers a way past the menu, for whoever reads with the keyboard or a screen reader."""
    m = re.search(r'<main\b([^>]*)>', h)
    if not m or '<header class="nav">' not in h:
        return h
    ja = re.search(r'\bid="([^"]+)"', m.group(1))
    if not ja:
        h = h[:m.start()] + f'<main id="conteudo"{m.group(1)}>' + h[m.end():]
    lang = (re.search(r'<html lang="(\w\w)', h) or [0, 'pt'])[1]
    return h.replace('<header class="nav">', f'<a class="pula" href="#{ja.group(1) if ja else "conteudo"}">{PULA.get(lang, PULA["pt"])}</a>\n<header class="nav">', 1)


def topo(lang, rel='', ave=None):
    """The bar at the top of every page, home included. The menus are <details>: they open without any script."""
    T, li = TXT[lang], itens(lang, rel)
    nome = next(x[3] for x in LINGUAS if x[2] == lang)
    ini = f'<a href="{T["home"]}">{T["inicio"]}</a>' if rel else ''
    return (f'<header class="nav"><div class="w"><a class="brand" href="{T["home"]}">{ave or brand_mark[0]}<span>NowHawk <span class="sob" lang="en">{T["sob"]}</span></span></a>'
            f'<nav class="nav-l" aria-label="{T["princ"]}">{li}</nav>'
            f'<div class="nav-r"><details class="lang"><summary aria-label="{lang.upper()}: {nome}">{GLOBO}<span>{lang.upper()}</span></summary><div class="lang-m">{linguas(lang)}</div></details>'
            f'<details class="mnav"><summary aria-label="{T["menu"]}"><span class="mi" aria-hidden="true"><i></i><i></i></span></summary><div class="mnav-p">'
            f'<nav aria-label="{T["princ"]}">{ini}{li}</nav><div class="flang">{linguas(lang)}</div></div></details></div></div></header>\n')


CAIXA = {
    'pt': ('Quem vê do alto fica por cima.', 'Toda segunda, às 6h45, no seu e-mail: os 3 fatos da semana que mexem com o seu negócio e 1 sinal de cada setor que você escolher. De graça.',
           [('morning-brief', 'Receber o Morning Brief'), ('indicadores', 'Ver os números de hoje'), ('calendario-economico', 'Ver o calendário de 2027')]),
    'en': ('See from above. Stay on top.', "Brazil's key numbers and dates, each with its official source.",
           [('en/brazil-interest-rate', 'See the interest rate'), ('en/brazil-economic-calendar', 'See the calendar'), ('en/brazil-inflation-rate', 'See the inflation rate')]),
}


def caixa(lang, rel=''):
    """The closing box: two next steps, never the page the reader is on."""
    h, p, ls = CAIXA[lang]
    a, b = [x for x in ls if x[0] != rel.strip('/')][:2]
    return (f'<aside class="box" aria-labelledby="box-t" style="margin-top:48px"><h2 id="box-t">{h}</h2><p>{p}</p>'
            f'<a class="btn" href="/{a[0]}/">{a[1]}</a><a class="try" href="/{b[0]}/">{b[1]}</a></aside>')


def endereco(lang):
    e = ENDERECO_RODAPE.replace('Endereço comercial', TXT[lang]['end'])
    return e.replace('CEP&nbsp;01452-001', '01452-001, Brazil') if lang == 'en' else e


def rodape(lang, ave=None):
    """The footer of every page, home included."""
    T = TXT[lang]
    g = ''.join(f'<nav aria-label="{esc(a)}"><h2>{esc(a)}</h2>' + ''.join(f'<a href="{u}">{esc(b)}</a>' for u, b in ls)
                + (''.join(f'<a href="{u}" rel="me noopener">{b}</a>' for u, b in REDES) if i == 1 else '') + '</nav>'
                for i, (a, ls) in enumerate(RODAPE[lang]))
    return (f'<footer class="foot"><div class="w"><div class="foot-g"><div><div class="fb">{ave or brand_mark[0]}<b>NowHawk</b><span class="fl" lang="en">{T["sob"]}</span></div>{endereco(lang)}</div>{g}</div>'
            f'<div class="foot-b"><span>{T["cr"].format(ano=datetime.now(BRT).year)}</span><div class="flang">{linguas(lang)}</div></div>'
            f'<p class="legal-id">{T["site"]}, <span>CNPJ 70.473.856/0001-60</span>.</p></div></footer>')


FORA_DA_BUSCA = 'noindex, follow'


def titulo(t, marca=' | NowHawk', limite=65):
    """The page title for the browser and for search: with the brand when it fits, whole without it when it does not."""
    return t + marca if len(t + marca) <= limite else t


def head(lang, title, desc, url, alt_url, ld, icon_tag, kind='website', extra_css='', robots='index, follow, max-image-preview:large, max-snippet:-1'):
    T = TXT[lang]
    ld_txt = json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')
    if alt_url:
        pt, en = (url, alt_url) if lang == 'pt' else (alt_url, url)
        alts = (f'<link rel="alternate" hreflang="pt-BR" href="{pt}">\n<link rel="alternate" hreflang="en" href="{en}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{pt}">')
    else:
        alts = f'<link rel="alternate" hreflang="{T["lang"]}" href="{url}">'
    return f'''<!DOCTYPE html>
<html lang="{T['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://cloud.umami.is; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://gateway.umami.is; form-action 'self'; base-uri 'self'; object-src 'none'; frame-src 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="{kind}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="NowHawk">
<meta property="og:locale" content="{T['locale']}">
<meta property="og:title" content="{esc(title.split(' | ')[0])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}assets/{OG[lang]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}assets/{OG[lang]}">
<meta name="theme-color" content="#1534C9">
{icon_tag}
<link rel="apple-touch-icon" href="{SITE}assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/instrument-serif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-sans-var.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}{EXTRA_CSS}{extra_css}</style>
<script type="application/ld+json">{ld_txt}</script>
<script defer src="https://cloud.umami.is/script.js" data-website-id="e9d4a90c-9717-4183-8d10-47822b18810d" data-domains="nowhawk.com,www.nowhawk.com" data-exclude-hash="true"></script>
</head>
<body>
%TOPO:{lang}%'''


def tail(lang, caixa_=True):
    return (f'%CAIXA:{lang}%\n' if caixa_ else '<div class="fim"></div>\n') + f'</main>\n{rodape(lang)}\n</body>\n</html>\n'


def crumbs_ld(url, trail):
    return {'@type': 'BreadcrumbList', '@id': url + '#crumbs', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(trail)]}


def write(out_dir, rel, page):
    """Saves a page and fills the marks that depend on its address (current menu item, closing box)."""
    page = re.sub(r'%TOPO:(\w+)%', lambda m: topo(m.group(1), rel), page)
    page = re.sub(r'%CAIXA:(\w+)%', lambda m: caixa(m.group(1), rel), page)
    page = page.replace('</head>', '<script src="/assets/menu.js" defer></script>\n</head>', 1)
    folder = os.path.join(out_dir, rel)
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8').write(page)
    print('built', SITE + rel.strip('/') + '/')
