/* Portada "sellos": toca un sello o desliza el dedo para cambiar de casa */
(function () {
  const s = document.getElementById('sellos');
  if (!s) return;
  const capas = s.querySelectorAll('.capa');
  const botones = s.querySelectorAll('.sello-b');
  const ir = casa => {
    s.dataset.casa = casa;
    capas.forEach(c => c.classList.toggle('activa', c.dataset.casa === casa));
    botones.forEach(b => b.setAttribute('aria-pressed', b.dataset.ir === casa ? 'true' : 'false'));
  };
  botones.forEach(b => b.addEventListener('click', () => ir(b.dataset.ir)));
  let x0 = 0, y0 = 0;
  s.addEventListener('pointerdown', e => { x0 = e.clientX; y0 = e.clientY; });
  s.addEventListener('pointerup', e => {
    const dx = e.clientX - x0, dy = e.clientY - y0;
    if (Math.abs(dx) < 50 || Math.abs(dx) < Math.abs(dy)) return;
    ir(dx < 0 ? 'verida' : 'eire');
  });
  ir('eire');
})();
