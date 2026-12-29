"""The weekly Morning Brief: the edition files, the rules they must pass and the seal of approval.

Each edition is one file, data/edicoes/AAAA-MM-DD.json (a Monday): three signals for everybody and one per sector,
all written by NowHawk, each with its source. Nothing here reads a website and nothing here writes text.

  python3 engine/edicoes.py confere data/edicoes/2026-12-28.json          the rules, one by one
  python3 engine/edicoes.py aprova data/edicoes/2026-12-28.json 2026-12-29  only after Tenório Rocha says yes to this text

The seal is a hash of the whole text. If a comma changes after the approval, the seal breaks, and neither the site nor
the e-mail uses the edition until it is approved again. Standard library only.
"""
import glob
import hashlib
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(ROOT, 'data', 'edicoes')
BRT = timezone(timedelta(hours=-3))
MESES = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
DIAS = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo']

# (slug, name, "for whom")
SETORES = [
    ('agro', 'Agronegócio', 'o agronegócio, do campo à exportação'),
    ('energia', 'Energia e clima', 'quem produz, vende ou consome muita energia'),
    ('financas', 'Serviços financeiros', 'bancos, seguradoras, fintechs e o mercado financeiro'),
    ('industria', 'Indústria e logística', 'a indústria, a logística e o comércio exterior'),
    ('publico', 'Setor público', 'o governo e quem vende para ele'),
    ('varejo', 'Varejo e consumo', 'o varejo e o consumo'),
]
NOME = {s: n for s, n, _ in SETORES}
QUEM_APROVA = 'Tenório Rocha'

# ---------------------------------------------------------------- the rules
OFICIAL = re.compile(r'(^|\.)(gov\.br|leg\.br|jus\.br|mp\.br|def\.br|mil\.br)$')
INVESTIR = re.compile(r'\b(compre|comprem|vend[ae]m?|invista|invistam|aposte|apostem|recomendamos|recomendo)\b', re.I)
SUBSTANTIVO = {'a', 'à', 'as', 'às', 'da', 'das', 'na', 'nas', 'de', 'pela', 'pelas', 'para', 'uma', 'sua', 'suas', 'em', 'cada', 'por', 'quem', 'que', 'e', 'ou'}
PARTIDO = re.compile(r'\b(PT|PL|PSDB|MDB|PSOL|bolsonarista|petista|lulista|esquerda|direita|centrão)\b')
LIMITE = {'titulo': 105, 'fato': 330, 'muda': 330, 'tema': 28, 'nota': 90, 'abertura': 130, 'assunto': 78, 'previa': 90}


def aconselha(t):
    """True when the text tells the reader to buy, sell or invest. 'a venda' and 'quem vende' are not advice."""
    for m in INVESTIR.finditer(t):
        antes = re.findall(r"[\wÀ-ÿ]+", t[:m.start()])
        if not (m.group(1).lower().startswith('vend') and antes and antes[-1].lower() in SUBSTANTIVO):
            return True
    return False


def do_texto(t, onde):
    e = []
    if re.search('[—–]', t):
        e.append(f'{onde}: tem travessão')
    if '!' in t:
        e.append(f'{onde}: tem exclamação')
    if aconselha(t):
        e.append(f'{onde}: parece recomendação de investimento')
    if PARTIDO.search(t):
        e.append(f'{onde}: cita partido ou lado político')
    for q in re.findall(r'[“"]([^”"]+)[”"]', t):
        if len(q.split()) > 25:
            e.append(f'{onde}: citação entre aspas com mais de 25 palavras')
    return e


def do_sinal(s, onde):
    e = []
    for k in ('tema', 'titulo', 'fato', 'muda'):
        v = s.get(k) or ''
        if not v.strip():
            e.append(f'{onde}: falta "{k}"')
        elif len(v) > LIMITE[k]:
            e.append(f'{onde}: "{k}" tem {len(v)} caracteres, o limite é {LIMITE[k]}')
        e += do_texto(v, f'{onde}, {k}')
    if s.get('nota'):
        e += do_texto(s['nota'], f'{onde}, nota')
        if len(s['nota']) > LIMITE['nota']:
            e.append(f'{onde}: "nota" longa demais')
    if s.get('peso') not in (1, 2, 3, 4, 5):
        e.append(f'{onde}: o peso vai de 1 a 5')
    fontes = s.get('fontes') or []
    if not fontes:
        e.append(f'{onde}: não tem fonte')
    oficiais = 0
    for f in fontes:
        nome, url = (list(f) + ['', ''])[:2]
        u = urlparse(url)
        if u.scheme != 'https' or not u.hostname or not nome.strip():
            e.append(f'{onde}: fonte sem nome ou sem link https')
        elif OFICIAL.search(u.hostname):
            oficiais += 1
    # a fact that only the press has may be told, with the outlet named in the sentence and the reading done by a person
    if fontes and not oficiais and not (s.get('imprensa') and 'segundo' in (s.get('fato') or '').lower()):
        e.append(f'{onde}: nenhuma fonte oficial. Se o fato só existe na imprensa, marque "imprensa" e escreva "segundo o veículo tal"')
    return e


def confere(ed):
    """Every rule the edition breaks, in Portuguese. An empty list means it can be shown for approval."""
    e = []
    try:
        d = date.fromisoformat(ed.get('data') or '')
        if d.weekday() != 0:
            e.append('a edição sai às segundas')
    except ValueError:
        return ['data inválida']
    # previa: the line after the subject in the inbox. Optional; without it goes the first sentence of the first "O que muda".
    for k in ('abertura', 'assunto') + (('previa',) if 'previa' in ed else ()):
        v = ed.get(k) or ''
        if not v.strip() or len(v) > LIMITE[k]:
            e.append(f'"{k}" vazio ou longo demais ({len(v)})')
        e += do_texto(v, k)
    if len(ed.get('gerais') or []) != 3:
        e.append('são 3 sinais gerais')
    for i, s in enumerate(ed.get('gerais') or [], 1):
        e += do_sinal(s, f'geral {i}')
    for slug, s in (ed.get('setores') or {}).items():
        e += [f'setor desconhecido: {slug}'] if slug not in NOME else do_sinal(s, NOME[slug])
    titulos = [s.get('titulo') for s in (ed.get('gerais') or []) + list((ed.get('setores') or {}).values())]
    if len(set(titulos)) != len(titulos):
        e.append('dois sinais com o mesmo título')
    for q, a in ed.get('perguntas') or []:  # shown on the site only, for whoever arrives from a search
        if not q.endswith('?') or len(q) > 90 or len(a) > 260:
            e.append(f'pergunta fora do padrão: {q}')
        e += do_texto(q + ' ' + a, 'perguntas')
    for x in ed.get('agenda') or []:
        try:
            if date.fromisoformat(x[0]) < d:
                e.append(f'agenda: {x[0]} já passou')
        except ValueError:
            e.append(f'agenda: data inválida {x[0]}')
    return e


# ---------------------------------------------------------------- the seal
def selo(ed):
    corpo = {k: v for k, v in ed.items() if k != 'aprovacao'}
    return hashlib.sha256(json.dumps(corpo, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:20]


def aprovada(ed):
    a = ed.get('aprovacao') or {}
    return a.get('por') == QUEM_APROVA and a.get('selo') == selo(ed) and not confere(ed)


def todas():
    out = []
    for p in sorted(glob.glob(os.path.join(PASTA, '????-??-??.json'))):
        with open(p, encoding='utf-8') as f:
            out.append(json.load(f))
    return out


def no_ar(hoje=None):
    """The editions the site may show, newest first: approved, and only from their Monday on.
    NH_PREVIA=1 (a local preview, never in the workflow) also shows the one that waits for approval."""
    hoje = hoje or datetime.now(BRT).date()
    previa = os.environ.get('NH_PREVIA') == '1' and not os.environ.get('GITHUB_ACTIONS')
    return [ed for ed in reversed(todas()) if date.fromisoformat(ed['data']) <= hoje and (aprovada(ed) or (previa and not confere(ed)))]


def proxima(hoje=None):
    hoje = hoje or datetime.now(BRT).date()
    return hoje + timedelta(days=(7 - hoje.weekday()) % 7 or 7)


def da_semana(ed, hoje=None):
    """Is this the edition of the current week? If a Monday passes without a new one, the site says "última edição" instead."""
    hoje = hoje or datetime.now(BRT).date()
    return (hoje - date.fromisoformat(ed['data'])).days < 7


def extenso(d, ano=True):
    return f'{d.day}{"º" if d.day == 1 else ""} de {MESES[d.month - 1]}' + (f' de {d.year}' if ano else '')


def main(argv):
    if len(argv) < 3 or argv[1] not in ('confere', 'aprova'):
        print(__doc__)
        return 2
    with open(argv[2], encoding='utf-8') as f:
        ed = json.load(f)
    erros = confere(ed)
    for x in erros:
        print('-', x)
    if erros:
        return 1
    if argv[1] == 'aprova':
        ed['aprovacao'] = {'por': QUEM_APROVA, 'em': date.fromisoformat(argv[3]).isoformat(), 'selo': selo(ed)}
        with open(argv[2], 'w', encoding='utf-8') as f:
            json.dump(ed, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(f'edição de {ed["data"]}: regras cumpridas; ' + ('aprovada' if aprovada(ed) else 'ainda sem aprovação'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
