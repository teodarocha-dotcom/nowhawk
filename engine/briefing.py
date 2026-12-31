"""/briefing-executivo/: what an executive briefing is, a template to copy and a real example from the last edition.

The definition of "briefing" in communication comes from the Senate's manual. Everything else is NowHawk's own text.
It never promises a briefing made to measure: the edition is the same for every reader."""
import divulgacoes as dv
import pecas
import semanal
from pages import SITE, esc

REL = 'briefing-executivo'
URL = SITE + REL + '/'
CRIADO, ATUALIZADO = '2026-12-31', '2026-12-31'
SENADO = ('Senado Federal, Manual de Comunicação da Secom, verbete Briefing', 'https://www12.senado.leg.br/manualdecomunicacao/glossario/briefing')

PARTES = [
    ('O fato', 'O que aconteceu, com número, data e lugar. Sem adjetivo.'),
    ('O que muda', 'O efeito no caixa, no custo, no prazo ou na regra de quem vai decidir.'),
    ('O peso', 'Uma nota de 1 a 5 para o tamanho e a urgência do efeito. A nota ordena a leitura.'),
    ('A fonte', 'O documento de origem, com o link para conferir.'),
    ('A decisão', 'O que precisa ser resolvido, por quem e até quando.'),
]
MODELO = [
    ('Assunto', 'uma frase com o que mudou'),
    ('O fato', 'o que aconteceu, com número e data'),
    ('O que muda', 'o efeito na empresa, em até 3 linhas'),
    ('Peso', 'de 1 a 5'),
    ('Fonte', 'nome do documento e link'),
    ('Decisão', 'o que resolver, quem resolve e até quando'),
]
COMPARA = [
    ('Serve para', 'Apoiar uma decisão', 'Registrar uma análise completa', 'Manter o leitor informado'),
    ('Tamanho', '1 página ou menos', 'O que a análise pedir', 'Varia a cada edição'),
    ('Traz', 'Fato, efeito, peso e fonte', 'Método, dados e anexos', 'Uma seleção de temas'),
]
PERGUNTAS = [
    ('O que é um briefing executivo?', 'É um resumo curto que prepara uma decisão. Diz o que aconteceu, o que isso muda para a empresa, quanto pesa e de onde vem a informação.'),
    ('Qual é a diferença entre briefing e briefing executivo?', 'Na comunicação, briefing é o documento que orienta um projeto, um evento ou uma campanha. O briefing executivo prepara uma decisão da diretoria.'),
    ('Que tamanho deve ter um briefing executivo?', '1 página ou menos. Se o tema pedir mais, o detalhe vai em anexo, e o briefing fica com o essencial.'),
    ('Quais erros tiram o valor de um briefing executivo?', 'Misturar fato com opinião, esconder a fonte, dar o mesmo destaque a tudo e terminar sem dizer o que precisa ser decidido.'),
    ('O Morning Brief é um briefing executivo?', 'Sim, no conteúdo. Na entrega, é uma newsletter: chega por e-mail toda segunda, às 6h45, de graça, com 3 fatos da semana e 1 sinal de cada setor que o leitor escolher.'),
    ('O NowHawk faz briefing sob medida?', 'Não. A edição é a mesma para todos os leitores. Cada um escolhe só os setores que quer receber.'),
]
CSS = '''
.mod{background:#fff;border-radius:18px;padding:26px 28px;margin:22px 0 0}.mod p{margin:0;padding:11px 0;border-top:1px solid var(--rule);display:grid;grid-template-columns:132px minmax(0,1fr);gap:16px;font-size:17px;line-height:1.5}
.mod p:first-child{border-top:0;padding-top:0}.mod p:last-child{padding-bottom:0}.mod b{font-weight:600}.mod span{color:var(--mute)}
.cmp td,.cmp th{text-align:left!important;vertical-align:top}.cmp th{white-space:nowrap}.cmp{min-width:640px}
@media(max-width:620px){.mod{padding:20px}.mod p{grid-template-columns:minmax(0,1fr);gap:2px}
.cmp{min-width:0;display:block}.cmp thead{display:none}.cmp tbody,.cmp tr{display:block}.cmp tr{padding:18px 20px;border-bottom:1px solid var(--rule)}.cmp tr:last-child{border-bottom:0}.cmp tr th,.cmp tr td{display:block;padding:0;border:0}.cmp tr th{font-size:17px;margin-bottom:8px}.cmp tr td{padding:6px 0}.cmp tr td::before{content:attr(data-l);display:block;font-size:14px;color:var(--mute)}}
'''


def build(out_dir, icon, eds):
    trail = [('Início', SITE), ('Briefing executivo', URL)]
    title = 'Briefing executivo: o que é, modelo e exemplo | NowHawk'
    desc = 'Briefing executivo é um resumo curto que prepara uma decisão: o fato, o que ele muda, o peso e a fonte. Veja o modelo para copiar e um exemplo real.'
    c = f'''{dv.crumbs(trail)}
<h1>O que é um briefing executivo.</h1>
<p class="lead">Briefing executivo é um resumo curto que prepara uma decisão. Diz o que aconteceu, o que isso muda para a empresa, quanto pesa e de onde vem a informação.</p>
<section class="sec" aria-labelledby="b1"><h2 id="b1">As 5 partes</h2><ul class="chg">{''.join(f'<li><b>{esc(a)}:</b> {esc(b)}</li>' for a, b in PARTES)}</ul></section>
<section class="sec" aria-labelledby="b2"><h2 id="b2">Modelo para copiar</h2>
<div class="mod">{''.join(f'<p><b>{esc(a)}</b><span>{esc(b)}</span></p>' for a, b in MODELO)}</div>
<p class="src2">Uso livre, em qualquer empresa, sem pedir licença.</p></section>
'''
    if eds:
        s = max(eds[0]['gerais'], key=lambda x: x['peso'])
        c += (f'<section class="sec" aria-labelledby="b3"><h2 id="b3">Um exemplo real</h2><p>Do Morning Brief de {semanal.extenso(semanal.dia(eds[0]))}. '
              f'A quinta parte, a decisão, fica com o leitor.</p>{semanal.sinal(s, s["tema"])}'
              f'<p class="go"><a href="/morning-brief/{eds[0]["data"]}/">Ler a edição inteira</a></p></section>\n')
    c += f'''<section class="sec" aria-labelledby="b4"><h2 id="b4">Briefing executivo, relatório e newsletter</h2>
<div class="scroll"><table class="tbl cmp"><thead><tr><th scope="col"></th><th scope="col">Briefing executivo</th><th scope="col">Relatório</th><th scope="col">Newsletter</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{esc(a)}</th><td data-l="Briefing executivo">{esc(x)}</td><td data-l="Relatório">{esc(y)}</td><td data-l="Newsletter">{esc(z)}</td></tr>' for a, x, y, z in COMPARA)}</tbody></table></div>
<p class="src2">Na comunicação, a palavra tem outro uso. O manual do Senado define briefing como o documento que reúne informações para planejar e executar um projeto, um evento ou uma campanha. Fonte: <a href="{SENADO[1]}" target="_blank" rel="noopener">{esc(SENADO[0])}</a>.</p></section>
<section class="pl" aria-labelledby="r1"><h2 id="r1" style="font:400 clamp(30px,4vw,40px)/1.08 var(--serif);margin:0 0 20px">Receba um toda segunda, de graça.</h2>{semanal.cadastro()}</section>
<section class="sec qa" aria-labelledby="b5"><h2 id="b5">Perguntas</h2>{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in PERGUNTAS)}</section>
<p class="note">{semanal.AVISO}</p>
'''
    ld = dv.article_ld(URL, 'O que é um briefing executivo', desc, CRIADO, ATUALIZADO, trail, [SENADO[1]], ['Briefing executivo', 'Tomada de decisão'])
    ld['@graph'].append({'@type': 'DefinedTerm', '@id': URL + '#termo', 'name': 'Briefing executivo', 'alternateName': 'Executive briefing', 'inLanguage': 'pt-BR', 'url': URL, 'description': PERGUNTAS[0][1]})
    ld['@graph'].append({'@type': 'FAQPage', '@id': URL + '#faq', 'inLanguage': 'pt-BR', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in PERGUNTAS]})
    semanal.pagina(out_dir, icon, REL, title, desc, c, ld, form=True)
    import os
    p = os.path.join(out_dir, REL, 'index.html')
    h = open(p, encoding='utf-8').read().replace('</style>', CSS + '</style>', 1)
    open(p, 'w', encoding='utf-8').write(h)
    return URL
