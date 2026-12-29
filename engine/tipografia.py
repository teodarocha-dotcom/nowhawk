"""Keeps short words and numbers with the word that follows them, so no line ends in a lone "4", "a" or "O".

Works on the finished pages and on the e-mail: only the visible text changes, never tags, addresses, scripts or data.
Standard library only.
"""
import re

NB = '\u00a0'
MES = 'janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro'
MONTH = 'January|February|March|April|May|June|July|August|September|October|November|December'
PULA = re.compile(r'<(script|style|textarea|pre|title)\b.*?</\1>|<!--.*?-->|<[^>]+>', re.S | re.I)
LINHA = re.compile(r'<(a|b|strong|em|i|span|abbr)\b', re.I)  # tags that go on in the same line
REGRAS = [
    (re.compile(rf'(?<![\d-])(\d{{1,2}}º?) de ({MES})\b'), rf'\1{NB}de{NB}\2'),            # 4 de janeiro
    (re.compile(rf'(\d{{1,2}}) (?=(?:{MONTH})\b)'), rf'\1{NB}'),                    # 4 January
    (re.compile(r'\bde (?=(?:19|20)\d\d\b)'), f'de{NB}'),                          # de 2027
    (re.compile(r'\b(\d) de (\d)\b'), rf'\1{NB}de{NB}\2'),                         # 5 de 5
    (re.compile(r'(US\$|R\$|\b(?:nº|[Aa]rts?\.|[Àà]s|peso|Lei|Decreto|Resolução)) (?=\d)'), rf'\1{NB}'),
    (re.compile(r'(\d) (?=(?:mil|milh|bilh|trilh))'), rf'\1{NB}'),                 # 30 mil
    (re.compile(r'(?<![\w.,/$])(\d{1,3}(?:,\d+)?[ºª]?) (?=[a-zà-ÿ])'), rf'\1{NB}'),  # 3 fatos, 90 dias
    (re.compile(r'(?<![\w-])([AaÀàEeÉéOoYyIU]) (?=[\w“"(+-])'), rf'\1{NB}'),         # a, e, o, é
]
EMAIL = re.compile(r'(?<![\w.@/-])([Ee]-mails?|(?:[Ss]egunda|[Tt]erça|[Qq]uarta|[Qq]uinta|[Ss]exta)-feira|[Aa]líquota-padrão|[Mm]atéria-prima|IPCA-15|Procon-SP)(?![\w-])')


def texto(t):
    for rx, por in REGRAS:
        t = rx.sub(por, t)
    return t


def pagina(h):
    corte = h.find('<body')
    cabeca, corpo = (h[:corte], h[corte:]) if corte >= 0 else ('', h)
    corpo = corpo.replace('&nbsp;', NB)
    out, i = [], 0
    for m in list(PULA.finditer(corpo)) + [None]:
        t = texto(corpo[i:m.start() if m else len(corpo)])
        if m and LINHA.match(m.group(0)):  # "e a <a>privacidade</a>"
            t = re.sub(r'(?<![\w-])([AaÀàEeÉéOoYyIU]|\d{1,3}) $', rf'\1{NB}', t)
        out.append(EMAIL.sub(r'<span style="white-space:nowrap">\1</span>', t))  # never "e-" or "quinta-" at the end of a line
        if m:
            out.append(m.group(0))
            i = m.end()
    return cabeca + ''.join(out).replace(NB, '&nbsp;')
