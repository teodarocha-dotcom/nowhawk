/* Menus of the inner pages: close on a click outside or on Esc, and remember the language chosen by the reader. */
{
const ds = document.querySelectorAll('.nav details');
document.addEventListener('click', e => ds.forEach(d => { if (d.open && (!d.contains(e.target) || e.target.closest('a'))) d.open = false; }));
document.addEventListener('keydown', e => { if (e.key === 'Escape') ds.forEach(d => { if (d.open) { d.open = false; d.querySelector('summary').focus(); } }); });
/* a wide table that scrolls sideways can be reached and scrolled with the keyboard */
const rolos = document.querySelectorAll('.scroll'), mede = () => rolos.forEach(d => {
  if (d.scrollWidth > d.clientWidth + 1) { d.tabIndex = 0; d.setAttribute('role', 'group'); d.setAttribute('aria-label', document.documentElement.lang.startsWith('en') ? 'Table, scrolls sideways' : 'Tabela que rola para o lado'); }
  else ['tabindex', 'role', 'aria-label'].forEach(a => d.removeAttribute(a));
});
if (rolos.length) { mede(); addEventListener('resize', mede); }
document.querySelectorAll('a[data-lang]').forEach(a => a.addEventListener('click', () => { try { localStorage.setItem('nh-lang', a.dataset.lang); } catch (e) {} }));
}
