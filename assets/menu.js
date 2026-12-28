/* Menus of the inner pages: close on a click outside or on Esc, and remember the language chosen by the reader. */
{
const ds = document.querySelectorAll('.nav details');
document.addEventListener('click', e => ds.forEach(d => { if (d.open && (!d.contains(e.target) || e.target.closest('a'))) d.open = false; }));
document.addEventListener('keydown', e => { if (e.key === 'Escape') ds.forEach(d => { if (d.open) { d.open = false; d.querySelector('summary').focus(); } }); });
document.querySelectorAll('a[data-lang]').forEach(a => a.addEventListener('click', () => { try { localStorage.setItem('nh-lang', a.dataset.lang); } catch (e) {} }));
}
