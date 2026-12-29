/* NowHawk: cadastro do Morning Brief, confirmação e escolhas do leitor.
   Só fala com a API do NowHawk e só quando a pessoa aperta um botão. */
(function () {
  'use strict';
  var API = 'https://nowhawk-api.netlify.app', T0 = performance.now();
  var NO_AR = /(^|\.)nowhawk\.com$/.test(location.hostname);
  var $ = function (i) { return document.getElementById(i); };
  function pede(rota, dados) {
    var c = window.AbortController ? new AbortController() : null;
    var fim = setTimeout(function () { if (c) c.abort(); }, 20000);
    return fetch(API + rota, { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(dados), signal: c ? c.signal : undefined })
      .then(function (r) { return r.json().catch(function () { return {}; }); })
      .then(function (j) { clearTimeout(fim); return j || {}; }, function (e) { clearTimeout(fim); throw e; });
  }
  function ocupa(b, texto) { b.dataset.t = b.dataset.t || b.textContent; b.disabled = true; b.setAttribute('aria-busy', 'true'); b.textContent = texto; }
  function solta(b) { b.disabled = false; b.removeAttribute('aria-busy'); b.textContent = b.dataset.t; }
  function marcados(f) { return [].slice.call(f.querySelectorAll('input[name=setor]:checked')).map(function (x) { return x.value; }); }
  /* e-mail que não cabe em uma linha quebra antes do @; o que cabe fica inteiro */
  function endereco(el) {
    var em = el.textContent, p = em.lastIndexOf('@');
    el.style.whiteSpace = 'nowrap'; var cabe = el.getBoundingClientRect().width <= el.parentNode.clientWidth; el.style.whiteSpace = '';
    if (cabe || p < 1) return;
    el.textContent = em.slice(0, p); el.appendChild(document.createElement('wbr')); el.appendChild(document.createTextNode(em.slice(p)));
  }
  function mostra(id) {
    [].slice.call(document.querySelectorAll('[data-passo]')).forEach(function (x) { x.hidden = x.id !== id; });
    var e = $(id); [].slice.call(e.querySelectorAll('.q-e')).forEach(endereco); try { e.focus({ preventScroll: true }); } catch (x) {} window.scrollTo(0, 0);
  }

  /* ---- cadastro */
  [].slice.call(document.querySelectorAll('form[data-cadastro]')).forEach(function (f) {
    f.addEventListener('input', function (ev) { if (ev.target.type === 'email') { ev.target.removeAttribute('aria-invalid'); f.querySelector('.cad-msg').textContent = ''; } });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var msg = f.querySelector('.cad-msg'), go = f.querySelector('button'), inp = f.querySelector('input[type=email]'), em = inp.value.trim();
      msg.textContent = '';
      if (em.length > 254 || !/^[^\s@<>"',;]+@[^\s@<>"',;]+\.[^\s@<>"',;]{2,}$/.test(em)) {
        msg.textContent = 'Confira o e-mail: falta alguma parte.'; inp.setAttribute('aria-invalid', 'true'); inp.focus(); return;
      }
      inp.removeAttribute('aria-invalid');
      if (!NO_AR) { msg.textContent = 'Esta é uma prévia: o cadastro só funciona em nowhawk.com.'; return; }
      ocupa(go, 'Enviando…');
      /* o servidor descarta envios feitos em menos de 2,5 s; quem for rápido espera esse mínimo */
      setTimeout(function () {
        pede('/api/inscrever', { email: em, setores: marcados(f), hp: f.querySelector('.cad-hp input').value, ms: Math.round(performance.now() - T0) }).then(function (j) {
          if (!j.ok) throw new Error('x');
          var ok = f.parentNode.querySelector('.cad-ok');
          ok.querySelector('b').textContent = em; f.hidden = true; ok.hidden = false; endereco(ok.querySelector('b')); try { ok.focus({ preventScroll: true }); } catch (x) {}
          /* o formulário some e a página encolhe: em tela pequena, a mensagem ficava acima do que a pessoa vê */
          var r = ok.getBoundingClientRect(); if (r.top < 90 || r.bottom > window.innerHeight) ok.scrollIntoView();
        }).catch(function () { msg.textContent = 'Não deu para enviar agora. Tente de novo em alguns minutos.'; }).then(function () { solta(go); });
      }, Math.max(0, 2700 - (performance.now() - T0)));
    });
    var volta = f.parentNode.querySelector('.cad-volta');
    if (volta) volta.addEventListener('click', function () {
      f.parentNode.querySelector('.cad-ok').hidden = true; f.hidden = false;
      var inp = f.querySelector('input[type=email]'); inp.focus(); inp.select();
    });
  });

  /* ---- páginas abertas pelo link do e-mail: o link vem depois do #, que não vai para nenhum servidor */
  var pag = document.querySelector('[data-link]');
  if (!pag) return;
  var m = /[#&]t=([A-Za-z0-9_.-]+)/.exec(location.hash || ''), t = m ? m[1] : '', d = null;
  try { d = JSON.parse(decodeURIComponent(escape(atob(t.split('.')[0].replace(/-/g, '+').replace(/_/g, '/'))))); } catch (e) { d = null; }
  var NOMES = JSON.parse(pag.getAttribute('data-link'));
  function ruim(texto) { $('ruim-t').textContent = texto; mostra('ruim'); }
  if (!d || !d.e || !Array.isArray(d.s)) { ruim('Este link está incompleto. Abra de novo o\u00a0e-mail e\u00a0toque no botão.'); return; }
  try { history.replaceState(null, '', location.pathname); } catch (e) {}
  [].slice.call(document.querySelectorAll('.q-e')).forEach(function (x) { x.textContent = d.e; });
  function lista(s) { var n = s.filter(function (k) { return NOMES[k]; }).map(function (k) { return NOMES[k]; }); return n.length ? n.join(', ') : 'nenhum, só os 3 sinais gerais'; }
  function falha(j, msg) {
    if (j.erro === 'vencido') ruim('O prazo deste link acabou. Peça outro na página do Morning Brief.');
    else if (j.erro === 'link') ruim('Este link foi alterado ou não vale mais. Peça outro na página do Morning Brief.');
    else msg.textContent = 'Não deu certo agora. Tente de novo em alguns minutos.';
  }

  if ($('confirma')) {
    $('q-s').textContent = lista(d.s);
    $('go').addEventListener('click', function () {
      var go = this, msg = $('msg'); ocupa(go, 'Confirmando…'); msg.textContent = '';
      pede('/api/confirmar', { t: t }).then(function (j) {
        if (j.ok && j.estado === 'novo') { if (j.segunda) $('ok-d').textContent = j.segunda.replace(/ /g, '\u00a0'); mostra('pronto'); } else if (j.ok) mostra('ja'); else falha(j, msg);
      }).catch(function () { falha({}, msg); }).then(function () { solta(go); });
    });
    mostra('confirma');
    return;
  }

  var f = $('esc'), msg = $('msg');
  pede('/api/preferencias', { t: t }).then(function (j) {
    if (!j.ok) { if (j.erro) falha(j, $('ab-m')); else throw new Error('x'); return; }
    if (j.estado === 'fora') { mostra('fora'); return; }
    [].slice.call(f.querySelectorAll('input[name=setor]')).forEach(function (x) { x.checked = j.setores.indexOf(x.value) >= 0; });
    mostra('escolhe');
  }).catch(function () { $('ab-m').textContent = 'Não deu para abrir as suas escolhas agora. Tente de novo em alguns minutos.'; });
  f.addEventListener('submit', function (ev) {
    ev.preventDefault(); var go = $('go'); ocupa(go, 'Salvando…'); msg.textContent = '';
    pede('/api/preferencias', { t: t, setores: marcados(f) }).then(function (j) {
      if (j.ok && j.estado === 'salvo') msg.textContent = 'Salvo. Vale a partir da próxima segunda.'; else if (j.estado === 'fora') mostra('fora'); else falha(j, msg);
    }).catch(function () { falha({}, msg); }).then(function () { solta(go); });
  });
  $('sai').addEventListener('click', function () {
    var b = this; ocupa(b, 'Saindo…'); msg.textContent = '';
    pede('/api/preferencias', { t: t, sair: true }).then(function (j) { if (j.ok) mostra('saiu'); else falha(j, msg); })
      .catch(function () { falha({}, msg); }).then(function () { solta(b); });
  });
})();
