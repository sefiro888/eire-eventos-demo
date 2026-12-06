/* Portada "apilado": toca una mitad (o desliza el dedo) para abrir esa casa */
(function () {
  const s = document.getElementById('apilado');
  if (!s) return;
  const mitades = s.querySelectorAll('.mitad');
  const abrir = casa => {
    s.dataset.casa = casa;
    mitades.forEach(m => m.classList.toggle('abierta', m.dataset.casa === casa));
  };
  mitades.forEach(m => m.addEventListener('click', e => {
    if (m.classList.contains('abierta') || e.target.closest('a')) return;
    abrir(m.dataset.casa);
  }));
  // Deslizar: hacia arriba abre Vérida (abajo), hacia abajo abre Eire (arriba); en ordenador, a izquierda y derecha
  let x0 = 0, y0 = 0;
  s.addEventListener('pointerdown', e => { x0 = e.clientX; y0 = e.clientY; });
  s.addEventListener('pointerup', e => {
    const dx = e.clientX - x0, dy = e.clientY - y0;
    const vertical = getComputedStyle(s).flexDirection === 'column';
    const d = vertical ? dy : dx;
    if (Math.abs(d) < 60 || Math.abs(d) < Math.abs(vertical ? dx : dy)) return;
    abrir(d < 0 ? 'verida' : 'eire');
  });
})();
