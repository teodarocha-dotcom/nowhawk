/* NowHawk: a conta do simulador. Tudo acontece no aparelho de quem lê: nada é enviado e nada é guardado. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); };
  var form = $('sim'), bruto = $('sim-d');
  if (!form || !bruto) return;
  var D = JSON.parse(bruto.textContent), campo = $('sim-v'), barra = $('sim-a'), botao = $('sim-ev');
  var k = 'dolar', valor = {}, ano = {}, relogio, aviso;
  var mil = function (n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };
  var reais = function (n) { return 'R$\u00a0' + mil(n); };
  var taxa = function (v) { var s = v.toFixed(2).replace('.', ','); return k === 'dolar' ? 'R$\u00a0' + s : s + '%'; };
  var conta = function (t) { var x = valor[k]; return k === 'dolar' ? x * t : k === 'selic' ? x * t / 100 : x * (1 + t / 100); };
  var frase = function (s, t) { return s.replace('{t}', taxa(t)).replace('{r}', reais(conta(t))).replace(/(R\$|US\$) /g, '$1\u00a0').replace(/ ([aoe]|é|de|do|da) (?=\S)/g, ' $1\u00a0'); };
  var ultimo = function (a) { return Math.max.apply(null, Object.keys(a).map(Number)); };
  // the years of an amount, from the lowest result to the highest
  var fila = function () { var a = D.temas[k].anos; return Object.keys(a).map(Number).sort(function (x, y) { return a[x] - a[y] || x - y; }); };
  var ponto = function (y) { return form.querySelector('.en[data-k="' + k + '"] [data-y="' + y + '"]'); };

  Object.keys(D.temas).forEach(function (q) { valor[q] = D.temas[q].v; ano[q] = ultimo(D.temas[q].anos); });

  function faixa() { var t = D.temas[k]; return 'Com o erro típico, de\u00a0' + reais(conta(t.lo)) + ' a\u00a0' + reais(conta(t.hi)) + '.'; }

  function resposta() {
    var t = D.temas[k], r = $('sim-r'), vazio = !valor[k];
    var s = reais(conta(t.m));
    r.textContent = s;
    r.setAttribute('data-l', s.length > 16 ? 3 : s.length > 12 ? 2 : 1);
    $('sim-fx').textContent = vazio ? 'Digite um valor para ver a\u00a0conta.' : faixa();
    $('sim-hj').textContent = frase(t.hj, t.h);
    doAno();
    clearTimeout(relogio);
    relogio = setTimeout(function () {
      $('sim-voz').textContent = vazio ? 'Digite um valor para ver a conta.' : frase(t.cp, t.m) + ': ' + s + '. ' + faixa();
    }, 900);
  }

  function doAno() {
    var t = D.temas[k], y = ano[k], v = t.anos[y], f = frase(t.ar, v);
    $('sim-y').textContent = y;
    $('sim-ar').textContent = f;
    barra.setAttribute('aria-valuetext', y + '. ' + f);
    form.querySelectorAll('.en[data-k="' + k + '"]').forEach(function (g) {
      var p = g.querySelector('[data-y="' + y + '"]'), on = g.querySelector('.on');
      on.style.transform = 'translate(' + p.getAttribute('cx') + 'px,' + p.getAttribute('cy') + 'px)';
    });
    barra.value = ponto(y).getAttribute('data-p');
  }

  function tema(q) {
    k = q;
    var t = D.temas[k];
    $('sim-lb').textContent = t.lb;
    $('sim-px').textContent = t.px;
    $('sim-cp').textContent = frase(t.cp, t.m);
    campo.value = valor[k] ? mil(valor[k]) : '';
    form.querySelectorAll('.en').forEach(function (g) { if (g.getAttribute('data-k') === k) g.removeAttribute('hidden'); else g.setAttribute('hidden', ''); });
    $('sim-ok').textContent = '';
    resposta();
  }

  function digitou() {
    var cru = campo.value, fim = cru.length - (campo.selectionEnd || 0), depois = cru.slice(cru.length - fim).replace(/\D/g, '').length;
    var n = cru.split(',')[0].replace(/\D/g, '').replace(/^0+/, '').slice(0, 11);
    valor[k] = n ? parseInt(n, 10) : 0;
    campo.value = n ? mil(valor[k]) : '';
    var p = campo.value.length, d = 0;
    while (p > 0 && d < depois) { p--; if (/\d/.test(campo.value.charAt(p))) d++; }
    if (document.activeElement === campo) campo.setSelectionRange(p, p);
    $('sim-ok').textContent = '';
    resposta();
  }

  function texto() {
    var t = D.temas[k];
    return (t.ev.replace('{v}', t.px + ' ' + mil(valor[k])) + ': ' + reais(conta(t.m)) + ' na projeção do mercado. ' + faixa() + ' Simulador do NowHawk: ' + D.url).replace(/\u00a0/g, ' ');
  }

  function diz(s) { $('sim-ok').textContent = s; clearTimeout(aviso); aviso = setTimeout(function () { $('sim-ok').textContent = ''; }, 6000); }

  function copia(s) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(s);
    return new Promise(function (ok, nao) {
      var a = document.createElement('textarea');
      a.value = s; a.style.cssText = 'position:fixed;top:0;opacity:0'; document.body.appendChild(a); a.select();
      var foi = false; try { foi = document.execCommand('copy'); } catch (e) { foi = false; }
      document.body.removeChild(a); botao.focus(); if (foi) ok(); else nao();
    });
  }

  var toque = !!navigator.share && window.matchMedia('(pointer: coarse)').matches;
  botao.textContent = toque ? 'Enviar a conta' : 'Copiar a conta';
  botao.hidden = false;
  botao.addEventListener('click', function () {
    if (!valor[k]) { campo.focus(); return; }
    var s = texto();
    if (toque) { navigator.share({ text: s }).catch(function (e) { if (e && e.name !== 'AbortError') copia(s).then(function () { diz('Conta copiada.'); }, function () { diz('Não deu para enviar. Tente de novo.'); }); }); return; }
    copia(s).then(function () { diz('Conta copiada.'); }, function () { diz('Não deu para copiar. Tente de novo.'); });
  });

  form.addEventListener('submit', function (e) { e.preventDefault(); campo.blur(); });
  form.querySelectorAll('[name=tema]').forEach(function (r) { r.addEventListener('change', function () { if (r.checked) tema(r.value); }); });
  campo.addEventListener('input', digitou);
  campo.addEventListener('focus', function () { setTimeout(function () { if (document.activeElement === campo) campo.select(); }, 0); });
  barra.addEventListener('input', function () {
    var v = Number(barra.value), perto = fila().reduce(function (a, b) { return Math.abs(ponto(b).getAttribute('data-p') - v) < Math.abs(ponto(a).getAttribute('data-p') - v) ? b : a; });
    ano[k] = perto; doAno();
  });
  barra.addEventListener('keydown', function (e) {
    var f = fila(), i = f.indexOf(ano[k]), passo = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 5, PageDown: -5, Home: -99, End: 99 }[e.key];
    if (!passo) return;
    e.preventDefault(); ano[k] = f[Math.min(Math.max(i + passo, 0), f.length - 1)]; doAno();
  });
  form.querySelectorAll('.en').forEach(function (g) {
    g.addEventListener('click', function (e) {
      var melhor = null, menor = Infinity;
      g.querySelectorAll('.d').forEach(function (c) {
        var b = c.getBoundingClientRect(), d = Math.pow(b.left + b.width / 2 - e.clientX, 2) + Math.pow(b.top + b.height / 2 - e.clientY, 2);
        if (d < menor) { menor = d; melhor = c; }
      });
      if (melhor) { ano[k] = Number(melhor.getAttribute('data-y')); doAno(); }
    });
  });
  // the browser may bring back the choice made before a reload
  tema((form.querySelector('[name=tema]:checked') || { value: 'dolar' }).value);
})();
