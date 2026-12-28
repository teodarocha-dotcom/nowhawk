"""Pages signed by, or about, Tenório Rocha: one reading column, a small portrait as signature.

The portrait lines up with the text beside it: its top with the capitals of the first line, its foot with the last
baseline. The negative margins below take the empty part of the line box off (computed from the font metrics)."""

CSS_CAPA = """
@font-face{font-family:'Instrument Serif';font-style:italic;font-weight:400;font-display:swap;src:url(/assets/fonts/instrument-serif-400-italic.woff2) format('woff2')}
/* one measure (--g, letter to letter) from the end of a text to a heading and from the heading to the next text; --g1 inside a group */
.art.w{max-width:760px;--tx:19px;--g1:24px;--g:44px;--h1:clamp(40px,4.7vw,58px)}
.art h1{font-size:var(--h1);line-height:1.04;margin:14px 0 0 -.02em}.art h1 span{display:block}
.art .dk{font-size:clamp(19px,1.8vw,22px);line-height:1.42;color:#3B4056;margin:calc(36px - 0.350em - .18*var(--h1)) 0 0;text-wrap:pretty}
.ass{display:grid;grid-template-columns:72px minmax(0,1fr);gap:18px;margin:calc(var(--g) - 0.350*clamp(19px,1.8vw,22px)) 0 calc(var(--g) - 0.440*var(--tx));padding:20px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.ret{display:block;border-radius:3px;background:#07090F;object-fit:cover}
.ass .ret{width:72px;height:90px}
.ass div{display:flex;flex-direction:column;justify-content:space-between;font-size:15px;line-height:1.4;color:var(--mute)}
.ass a{font:400 27px/1.1 var(--serif);color:var(--ink);text-decoration:none;margin-top:-0.170em}.ass a:hover{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.ass .c{color:var(--ink)}.ass span:last-child{margin-bottom:-0.340em}
.art>p,.pf p{font-size:19px;line-height:1.6;color:#1C2238;margin:0 0 18px;text-wrap:pretty}
.art>p.src2{font-size:14px;color:var(--mute);margin-top:18px}
.art a:not([class]),.pf p a{text-decoration-color:rgba(21,52,201,.5);text-decoration-thickness:1px;text-underline-offset:4px}.art a:not([class]):hover,.pf p a:hover{text-decoration-color:currentColor}
.art .ass a,.art .crumbs a{text-decoration:none}
.art>h2{font:400 clamp(34px,3.6vw,44px)/1.08 var(--serif);letter-spacing:-.008em;color:var(--co);margin:calc(var(--g) - 0.440*var(--tx) - 0.160em) 0 calc(var(--g) - 0.440*var(--tx) - 0.200em);text-wrap:balance}
.art>h3{font:400 clamp(28px,2.6vw,31px)/1.12 var(--serif);margin:calc(var(--g) - 0.440*var(--tx) - 0.180em) 0 calc(var(--g) - 0.440*var(--tx) - 0.220em);text-wrap:balance}
.art>p.pb{line-height:0;margin:calc(var(--g1) - 0.440*var(--tx) - 18px) 0 0;padding-bottom:calc(0.440*var(--tx))}.art>p.pb .bt{line-height:1.4}
.bt{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:999px;background:var(--co);color:#fff;font-weight:600;font-size:17px;text-decoration:none}.bt:hover{background:var(--co2)}
.art>p.tese{font:italic 400 clamp(30px,3vw,38px)/1.16 var(--serif);color:var(--ink);margin:calc(var(--g) - 0.440*var(--tx) - 0.200em) 0 calc(var(--g) - 0.440*var(--tx) - 0.240em);text-wrap:balance}
.tese span{display:block}
.art>p.fts{font-size:14px;line-height:1.6;color:var(--mute);margin:calc(var(--g) - 0.440*var(--tx)) 0 0;padding-top:18px;border-top:1px solid var(--rule)}.art>p.fts{max-width:none}.art>p.fts a:not([class]){text-decoration-color:var(--rule)}.art>p.fts b{color:var(--ink);font-weight:600}.art>p.src2{margin-top:calc(var(--g1) - 0.880em)}
.art .box{margin-top:var(--g)}
.pf{display:grid;grid-template-columns:270px minmax(0,1fr);gap:36px;margin:22px 0 0}
.pf figure{position:relative;margin:0}.pf .ret{position:absolute;inset:0;width:100%;height:100%;object-position:50% 20%}
.pf h1{font-size:50px;line-height:1.04;margin:-0.140em 0 0 -.012em}
.pf .crg{font-size:17px;line-height:1.4;font-weight:600;color:var(--co);margin:8px 0 20px}
.pf p{font-size:18px;margin-bottom:16px;text-wrap:wrap}.pf p:last-child{margin-bottom:-0.440em}
@media(max-width:700px){.art.w{--tx:18px}br.d{display:none}.pf{display:block}.pf .ret{position:static;width:200px;height:250px}.pf h1{font-size:42px;margin-top:22px}.pf p:last-child{margin-bottom:0}.art>p{font-size:18px}.art>p.fts,.art>p.src2{font-size:14px}.bt{width:100%}}
"""

ALT = 'Retrato em preto e branco de Tenório Rocha, de barba e óculos de armação laranja, olhando para a câmera.'


def assinatura(meta):
    return (f'<div class="ass"><img class="ret" src="/assets/tenorio-rocha-rosto.webp" width="480" height="600" alt="{ALT}">'
            '<div><a href="/quem-faz/" rel="author">Tenório Rocha</a>'
            f'<span class="c">Diretor de Inteligência do&nbsp;NowHawk</span><span>{meta}</span></div></div>')
