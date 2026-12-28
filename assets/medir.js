/* NowHawk: tira ou devolve este navegador da contagem de visitas (Umami, sem cookies).
   nowhawk.com/#nao-contar tira; nowhawk.com/#contar coloca de volta. Nenhum dado pessoal é enviado. */
(function () {
  'use strict';
  var h = location.hash;
  if (h !== '#nao-contar' && h !== '#contar') return;
  try {
    if (h === '#nao-contar') localStorage.setItem('umami.disabled', '1'); else localStorage.removeItem('umami.disabled');
  } catch (e) { return; }
  var b = document.createElement('div');
  b.setAttribute('role', 'status');
  b.textContent = h === '#nao-contar' ? 'Este navegador não entra mais na contagem de visitas.' : 'Este navegador voltou a entrar na contagem de visitas.';
  b.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:2147483000;background:#0A0F24;color:#EFEDE7;padding:12px 16px;text-align:center;' +
    'font:15px/1.35 "Instrument Sans",system-ui,sans-serif;border-bottom:1px solid rgba(239,237,231,.16)';
  (document.body || document.documentElement).appendChild(b);
  setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 7000);
})();
