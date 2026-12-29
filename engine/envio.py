"""Sends the weekly Morning Brief: every Monday, 6:45 in Brasília, one edition, with the sectors each reader chose.

  python3 engine/envio.py ver AAAA-MM-DD arquivo.html [setor,setor]   writes the e-mail to a file, to look at it
  python3 engine/envio.py teste                                       one e-mail, only to the owner (BRIEF_TEST_TO)
  python3 engine/envio.py enviar                                      to the readers, when every lock below is open

The locks, all of them: "ligado" is true in data/envio.json; today is Monday and there is an edition with today's date;
the edition follows the rules and has the seal of approval (engine/edicoes.py); it was not sent yet. If one is closed,
nothing goes out and the run ends in peace: a week without an edition is better than a week with a wrong one.
Two more, checked against the real services right before the first e-mail: the page of the edition is on the site, and the
link to change sectors or leave, signed here, is accepted by the API (both need the same Resend key).

The log and the files in this repository are public: they never show an address, a sector with readers or how many
readers there are. Standard library only.
"""
import base64
import hashlib
import hmac
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edicoes  # noqa: E402
import tipografia  # noqa: E402
from edicoes import BRT, NOME, ROOT, SETORES  # noqa: E402

SITE = 'https://nowhawk.com'
API = 'https://nowhawk-api.netlify.app'
RESEND = os.environ.get('RESEND_URL', 'https://api.resend.com')
CONFIG = os.path.join(ROOT, 'data', 'envio.json')
ENVIADAS = os.path.join(ROOT, 'data', 'enviadas.json')
REMETENTE = ('CNPJ 70.473.856/0001-60<br>Avenida Brigadeiro Faria Lima, 1811, ESC&nbsp;1119, Jardim Paulistano<br>'
             'São Paulo&nbsp;(SP), CEP&nbsp;01452-001')
CO, INK, MUTE, RULE, PALE, SIG = '#1534C9', '#0A0F24', '#5B6072', '#D4D0C6', '#C9D2FF', '#FF5B3A'
SANS = "'Instrument Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "'Instrument Serif',Georgia,'Times New Roman',serif"
FONTS = ''.join(
    "@font-face{font-family:'%s';font-style:%s;font-weight:%s;src:url(%s/assets/fonts/%s) format('woff2')}" % f
    for f in (('Instrument Serif', 'normal', '400', SITE, 'instrument-serif-400.woff2'),
              ('Instrument Serif', 'italic', '400', SITE, 'instrument-serif-400-italic.woff2'),
              ('Instrument Sans', 'normal', '400 700', SITE, 'instrument-sans-var.woff2')))
MOBILE = ('@media (max-width:480px){.px{padding-left:20px!important;padding-right:20px!important}'
          '.pl{padding-left:20px!important}.pr{padding-right:20px!important}.hero{font-size:34px!important}}')
# The old Outlook for Windows draws with Word: it ignores max-width and, when a web font is declared, turns every text into
# Times. It gets no web font, plain fonts by name and a table of 600 px around the letter.
MSO = ('<!--[if mso]><style>td,p,div,span,a{font-family:Arial,sans-serif !important}'
       'h1,h2,h3,.sf{font-family:Georgia,serif !important}</style><![endif]-->')
CAIXA = ('<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0"><tr><td><![endif]-->\n',
         '\n<!--[if mso]></td></tr></table><![endif]-->')
LEGAL = 'Informação e análise, não recomendação de investimento.'


def e(s):
    return html.escape(s).replace('R$ ', 'R$&nbsp;').replace('US$ ', 'US$&nbsp;')


def junto(s):
    """No line starts with a lone year or ends the paragraph with one short word: "em 2011", "empresas, 3,3%."."""
    s = re.sub(r'\b(em|até|desde) (?=(?:19|20)\d\d\b)', r'\1' + tipografia.NB, s)
    return re.sub(r' (\S{1,6})$', tipografia.NB + r'\1', s)


def trava(cor):
    """A background that the dark mode of Gmail on the iPhone does not turn upside down: it keeps the white logo readable."""
    return f'background-color:{cor};background-image:linear-gradient({cor},{cor})'


def ponto(n):
    return SIG if n >= 4 else CO if n == 3 else '#9AA0B4'


# ---------------------------------------------------------------- the e-mail
def render(ed, setores, link, sair):
    """(subject, html, text) of one edition for one set of sectors. link: the edition on the site; sair: the choices page."""
    pad = 'padding-left:28px;padding-right:28px'
    dia = date.fromisoformat(ed['data'])
    quando = f'Segunda-feira, {edicoes.extenso(dia)}'
    escolhidos = [(s, ed['setores'][s]) for s, _, _ in SETORES if s in setores and s in ed.get('setores', {})]

    def secao(titulo, sub=''):
        return (f'<tr><td class="px" style="{pad};padding-top:40px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">'
                f'<tr><td style="padding:0 0 18px;border-bottom:1px solid {INK}">'
                f'<h2 style="margin:0;font:400 34px/1.05 {SERIF};color:{INK};letter-spacing:-.01em">{e(titulo)}</h2>'
                + (f'<p style="margin:8px 0 0;font:15px/1.45 {SANS};color:{MUTE}">{sub}</p>' if sub else '')
                + '</td></tr></table></td></tr>')

    def par(rotulo, texto):
        return (f'<p style="margin:14px 0 0;font:16px/1.55 {SANS};color:{INK}"><span style="font-weight:600">{rotulo}</span> '
                f'{e(junto(texto))}</p>')

    def sinal(s, rotulo, ultimo):
        links = '<br>'.join(f'<a href="{html.escape(u)}" style="color:{CO};text-decoration:underline">{e(n)}</a>' for n, u in s['fontes'])
        return (f'<tr><td class="px" style="{pad}"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">'
                f'<tr><td style="padding:26px 0 28px;border-bottom:{"none" if ultimo else "1px solid " + RULE}">'
                f'<div style="font:14px/1.4 {SANS};color:{MUTE}"><span style="color:{ponto(s["peso"])};font-size:13px">&#9679;</span>'
                f'&nbsp; {e(rotulo)}, peso {s["peso"]} de 5</div>'
                f'<h3 style="margin:8px 0 0;font:400 27px/1.14 {SERIF};color:{INK}">{e(junto(s["titulo"]))}</h3>'
                + par('O fato:', s['fato']) + par('O que muda:', s['muda'])
                + f'<p style="margin:14px 0 0;font:14px/1.7 {SANS};color:{MUTE}">{links}'
                + (f'<br>{e(s["nota"])}' if s.get('nota') else '') + '</p></td></tr></table></td></tr>')

    gerais = ''.join(sinal(s, s['tema'], i == 2) for i, s in enumerate(ed['gerais']))
    dos_setores = ''
    if escolhidos:
        dos_setores = secao('Nos seus setores.') + ''.join(sinal(s, NOME[k], i == len(escolhidos) - 1) for i, (k, s) in enumerate(escolhidos))
    linhas = ''.join(
        f'<tr><td valign="middle" style="padding:14px 0;border-bottom:1px solid {RULE}">'
        f'<div style="font:16px/1.35 {SANS};color:{INK}">{e(a)}</div>'
        f'<div style="margin-top:2px;font:13px/1.4 {SANS};color:{MUTE}">{e(c)}</div></td>'
        f'<td class="sf" valign="middle" align="right" style="padding:14px 0 14px 12px;border-bottom:1px solid {RULE};'
        f'font:400 30px/1 {SERIF};color:{CO};white-space:nowrap">{e(b)}</td></tr>' for a, b, c in ed['numeros'])
    dm = lambda iso: date.fromisoformat(iso).strftime('%d/%m')
    datas = ''.join(
        f'<tr><td class="sf" valign="top" width="72" style="padding:12px 0;border-bottom:1px solid {RULE};font:400 22px/1.2 {SERIF};color:{CO}">{dm(d)}</td>'
        f'<td valign="top" style="padding:13px 0;border-bottom:1px solid {RULE};font:16px/1.4 {SANS};color:{INK}">{e(t)}</td></tr>'
        for d, t in ed.get('agenda') or [])
    tabela = lambda x: (f'<tr><td class="px" style="{pad}"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">{x}</table></td></tr>')
    # the first line after the subject in the inbox: what to do about it, not the subject again
    previa = ed.get('previa') or re.split(r'(?<=[.!?])\s', ed['gerais'][0]['muda'])[0]
    logo = (f'<img src="{SITE}/assets/email/nowhawk-%s.png" width="%d" height="%d" alt="NowHawk" '
            f'style="display:block;border:0;font:700 19px {SANS};color:#FFFFFF">')
    corpo = (
        '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light only">'
        f'<title>{e(ed["assunto"])}</title><!--[if !mso]><!--><style>{FONTS}</style><!--<![endif]--><style>{MOBILE}</style>{MSO}</head>\n'
        f'<body style="margin:0;padding:0;background:{CO}">\n'
        f'<div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;color:{CO}">{e(previa)}{"&#8199;&#847;" * 40}</div>\n'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="{CO}" style="background:{CO}"><tr><td align="center">\n'
        + CAIXA[0] + '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;text-align:left">\n'
        '<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>'
        f'<td class="pl" width="144" bgcolor="{CO}" style="{trava(CO)};padding:26px 20px 14px 28px"><a href="{SITE}/" style="text-decoration:none">{logo % ("cobalto", 144, 28)}</a></td>'
        f'<td class="sf pr" align="right" style="padding:26px 28px 14px 0;font:italic 400 20px/1 {SERIF};color:{PALE}">Morning Brief</td></tr></table></td></tr>\n'
        f'<tr><td class="px" style="{pad};padding-top:24px;padding-bottom:38px"><p style="margin:0;font:15px/1.45 {SANS};color:{PALE}">{e(quando)}</p>'
        f'<h1 class="hero" style="margin:12px 0 0;font:400 40px/1.06 {SERIF};color:#FFFFFF;letter-spacing:-.015em">{e(junto(ed["abertura"]))}</h1></td></tr>\n'
        '<tr><td bgcolor="#FFFFFF" style="background:#FFFFFF;padding-bottom:40px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">\n'
        + secao('Os 3 sinais da semana.', 'O fato vem da fonte. O peso, de 1 a 5, e o que muda são avaliação do NowHawk.') + gerais + dos_setores
        + secao('Números da semana.', 'Banco Central e IBGE') + tabela(linhas)
        + (secao('Na agenda.') + tabela(datas) if datas else '')
        + f'<tr><td class="px" style="{pad};padding-top:26px"><a href="{html.escape(link)}" style="font:600 16px/1.4 {SANS};color:{CO};text-decoration:underline">'
          'Ler a edição inteira no site, com todos os setores</a></td></tr></table></td></tr>\n'
        f'<tr><td class="px" bgcolor="{INK}" style="{trava(INK)};{pad};padding-top:32px;padding-bottom:14px">{logo % ("noite", 124, 24)}</td></tr>'
        f'<tr><td class="px" bgcolor="{INK}" style="background:{INK};{pad};padding-top:8px;padding-bottom:36px">'
        f'<p class="sf" style="margin:0;font:italic 400 20px/1.2 {SERIF};color:#FFFFFF">Saiba antes da reunião.</p>'
        f'<p style="margin:20px 0 0;font:14px/1.6 {SANS};color:{PALE}">Texto do NowHawk, preparado com apoio de inteligência artificial e aprovado por uma pessoa '
        'antes do envio. Achou um erro? Responda este e-mail.</p>'
        f'<p style="margin:12px 0 0;font:14px/1.6 {SANS};color:{PALE}">Você recebe este e-mail porque confirmou o cadastro em nowhawk.com.</p>'
        f'<p style="margin:12px 0 0;font:14px/1.9 {SANS}"><a href="{html.escape(sair)}" style="color:#FFFFFF;text-decoration:underline">Trocar de setor ou parar de receber</a><br>'
        f'<a href="{SITE}/privacidade/" style="color:#FFFFFF;text-decoration:underline">Privacidade</a></p>'
        f'<p style="margin:16px 0 0;font:13px/1.6 {SANS};color:#8F97B8">{LEGAL} Dados do Banco Central sob licença ODbL.</p>'
        f'<p style="margin:12px 0 0;font:13px/1.6 {SANS};color:#8F97B8">NowHawk, um produto NeuroplianceLAB<br>{REMETENTE}</p></td></tr>\n'
        '</table>' + CAIXA[1] + '</td></tr></table>\n</body></html>')
    t = [ed['assunto'], '', quando, '', ed['abertura'], '', 'OS 3 SINAIS DA SEMANA', '']

    def em_texto(s, rotulo):
        return ([s['titulo'], f'{rotulo}, peso {s["peso"]} de 5', f'O fato: {s["fato"]}', f'O que muda: {s["muda"]}']
                + [f'{n}: {u}' for n, u in s['fontes']] + ([s['nota']] if s.get('nota') else []) + [''])
    for s in ed['gerais']:
        t += em_texto(s, s['tema'])
    if escolhidos:
        t += ['NOS SEUS SETORES', '']
        for k, s in escolhidos:
            t += em_texto(s, NOME[k])
    t += ['NÚMEROS DA SEMANA'] + [f'- {a}: {b} ({c})' for a, b, c in ed['numeros']] + ['']
    if ed.get('agenda'):
        t += ['NA AGENDA'] + [f'- {dm(d)}: {x}' for d, x in ed['agenda']] + ['']
    t += [f'Ler no site: {link}', f'Trocar de setor ou parar de receber: {sair}', '',
          'Texto do NowHawk, preparado com apoio de inteligência artificial e aprovado por uma pessoa antes do envio.', LEGAL,
          'NowHawk, um produto NeuroplianceLAB. ' + REMETENTE.replace('<br>', '. ').replace('&nbsp;', ' ')]
    return ed['assunto'], tipografia.pagina(corpo), '\n'.join(t)


# ---------------------------------------------------------------- the reader's own link
def b64u(b):
    return base64.urlsafe_b64encode(b).decode().rstrip('=')


def assina(email, setores, dia, dias=400):
    """The same recipe as api/lib/shared.mts: the link opens only the choices of this address. It counts from the day of the
    edition, not from now, so a second run writes the very same e-mail."""
    chave = hashlib.sha256(('nowhawk-morning-brief|' + os.environ['RESEND_API_KEY'].strip()).encode()).digest()
    fim = datetime.fromisoformat(dia).replace(tzinfo=BRT) + timedelta(days=dias)
    corpo = b64u(json.dumps({'p': 'p', 'e': email, 's': sorted(setores), 'x': int(fim.timestamp())}, separators=(',', ':')).encode())
    return corpo + '.' + b64u(hmac.new(chave, corpo.encode(), hashlib.sha256).digest())


# ---------------------------------------------------------------- Resend
def resend(metodo, caminho, dados=None, cabecalhos=None, vezes=4):
    chave = os.environ.get('RESEND_API_KEY', '').strip()
    if not chave:
        raise RuntimeError('RESEND_API_KEY ausente')
    ultimo = ''
    for n in range(vezes):
        req = urllib.request.Request(RESEND + caminho, data=json.dumps(dados).encode() if dados is not None else None, method=metodo, headers={
            'Authorization': f'Bearer {chave}', 'Content-Type': 'application/json', 'User-Agent': 'NowHawkBrief/2', **(cabecalhos or {})})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                bruto = r.read()
            time.sleep(float(os.environ.get('RESEND_PAUSA', '0.6')))  # under the limit of calls a second
            return json.loads(bruto) if bruto else {}
        except urllib.error.HTTPError as err:
            ultimo = f'HTTP {err.code}'  # the body can hold an address: it never goes to the log
            if err.code not in (429, 500, 502, 503, 504):
                break
        except (urllib.error.URLError, TimeoutError):
            ultimo = 'sem resposta'
        time.sleep(3 * (n + 1) * float(os.environ.get('RESEND_PAUSA', '0.6')) / 0.6)
    raise RuntimeError(f'Resend {metodo} {caminho.split("?")[0].split("/")[1]}: {ultimo}')


def leitores(cfg):
    """(address, sectors) of everybody on the list who did not leave."""
    por_id = {v: k for k, v in cfg['setores'].items()}
    depois = None
    while True:
        q = {'segment_id': cfg['lista'], 'limit': 100}
        if depois:
            q['after'] = depois
        got = resend('GET', '/contacts?' + urllib.parse.urlencode(q))
        lote = got.get('data') or []
        for c in lote:
            if c.get('unsubscribed') or not c.get('email'):
                continue
            tem = resend('GET', f'/contacts/{urllib.parse.quote(c["email"])}/topics').get('data') or []
            yield c['email'], sorted(por_id[t['id']] for t in tem if t.get('subscription') == 'opt_in' and t.get('id') in por_id)
        if not got.get('has_more') or not lote:
            return
        depois = lote[-1]['id']


def carta(cfg, ed, email, setores, assunto_extra=''):
    t = assina(email, setores, ed['data'])
    link = f'{SITE}/morning-brief/{ed["data"]}/'
    assunto, corpo, texto = render(ed, setores, link, f'{SITE}/morning-brief/preferencias/#t={t}')
    return {'from': cfg['de'], 'to': [email], 'reply_to': cfg['responder_para'], 'subject': assunto_extra + assunto, 'html': corpo, 'text': texto,
            'headers': {'List-Unsubscribe': f'<{API}/api/sair?t={t}>', 'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click'}}


def pagina_no_ar(ed, minutos=20):
    """The e-mail links to the page of the edition: wait for it, and never send a link that opens a 404."""
    url = f'{SITE}/morning-brief/{ed["data"]}/'
    passo = float(os.environ.get('ESPERA_PAGINA', '30'))
    for n in range(int(minutos * 60 / 30)):
        try:
            with urllib.request.urlopen(urllib.request.Request(f'{url}?v={int(time.time())}', headers={'User-Agent': 'NowHawkBrief/2'}), timeout=30) as r:
                if r.status == 200:
                    return True
        except (urllib.error.URLError, TimeoutError):
            pass
        time.sleep(passo)
    return False


def saida_funciona(ed):
    """Does the API open a link signed here? With another Resend key on Netlify it answers 400, and nobody could leave the list.
    The address below is ours and is not a reader: the API only says that it is not on the list."""
    dados = json.dumps({'t': assina('conferencia@nowhawk.com', [], ed['data'])}).encode()
    for n in range(4):
        req = urllib.request.Request(f'{API}/api/preferencias', data=dados, method='POST',
                                     headers={'Origin': SITE, 'Content-Type': 'text/plain', 'User-Agent': 'NowHawkBrief/2'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read()).get('ok') is True
        except urllib.error.HTTPError as err:
            if err.code in (400, 403, 410):
                return False
        except (urllib.error.URLError, TimeoutError, ValueError):
            pass
        time.sleep(5 * (n + 1) * float(os.environ.get('RESEND_PAUSA', '0.6')) / 0.6)
    return False


SEM_SAIDA = ('nada enviado: o link de trocar setor ou sair não abre. A chave RESEND_API_KEY do GitHub tem de ser a mesma do Netlify '
             '(projeto nowhawk-api)')


def le(caminho, padrao):
    try:
        with open(caminho, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return padrao


def enviar(cfg, agora=None):
    agora = agora or datetime.now(BRT)
    hoje = agora.date().isoformat()
    ed = next((x for x in edicoes.todas() if x['data'] == hoje), None)
    enviadas = le(ENVIADAS, [])
    motivo = ('o envio está desligado' if cfg.get('ligado') is not True else 'hoje não é segunda' if agora.weekday() != 0
              else 'não há edição de hoje' if not ed else 'a edição de hoje não está aprovada' if not edicoes.aprovada(ed)
              else 'a edição de hoje já foi enviada' if hoje in enviadas else 'passou das 12h' if agora.hour >= 12 else '')
    if motivo:
        print('nada a enviar:', motivo)
        return 0
    hh, mm = map(int, cfg['hora'].split(':'))
    marcada = agora.replace(hour=hh, minute=mm, second=0, microsecond=0)
    quando = {'scheduled_at': marcada.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} if agora < marcada - timedelta(minutes=3) else {}
    if not pagina_no_ar(ed):
        print('nada enviado: a página da edição ainda não está no site', file=sys.stderr)
        return 1  # the next run of the morning tries again
    if not saida_funciona(ed):
        print(SEM_SAIDA, file=sys.stderr)
        return 1
    falhou = False
    for email, setores in leitores(cfg):
        # the same edition to the same address has the same key: if the run stops halfway and starts again, nobody gets it twice
        chave = hashlib.sha256(f'{hoje}|{email.lower()}'.encode()).hexdigest()
        try:
            resend('POST', '/emails', {**carta(cfg, ed, email, setores), **quando}, {'Idempotency-Key': chave})
        except RuntimeError as err:
            if 'HTTP 409' in str(err):  # Resend already has this edition for this address, from an earlier run
                continue
            falhou = True
            print('um envio falhou:', err, file=sys.stderr)
    if falhou:
        return 1  # the next run of the morning tries again; the key above stops repeats
    with open(ENVIADAS, 'w', encoding='utf-8') as f:
        json.dump(sorted(set(enviadas + [hoje])), f)
    print('edição pronta para as', cfg['hora'])
    return 0


def main(argv):
    modo = argv[1] if len(argv) > 1 else ''
    cfg = le(CONFIG, {})
    if modo == 'ver':
        ed = le(os.path.join(edicoes.PASTA, argv[2] + '.json'), None)
        setores = argv[4].split(',') if len(argv) > 4 and argv[4] else []
        with open(argv[3], 'w', encoding='utf-8') as f:
            f.write(render(ed, setores, f'{SITE}/morning-brief/{ed["data"]}/', f'{SITE}/morning-brief/preferencias/')[1])
        return 0
    if modo == 'teste':
        para = os.environ.get('BRIEF_TEST_TO', '').strip()
        if not para:
            raise SystemExit('Falta o segredo BRIEF_TEST_TO.')
        ed = edicoes.todas()[-1]
        erros = edicoes.confere(ed)
        if erros:
            print('\n'.join(erros))
            return 1
        if not saida_funciona(ed):
            print(SEM_SAIDA)
            return 1
        resend('POST', '/emails', carta(cfg, ed, para, [s for s in ed['setores']], '[Teste] '))
        print('teste enviado')
        return 0
    if modo == 'enviar':
        return enviar(cfg)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
