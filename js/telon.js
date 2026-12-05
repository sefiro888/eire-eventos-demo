/* Portada "telón": la costura se desliza con calma de una casa a otra,
   se detiene unos segundos en cada una y se puede arrastrar o elegir. */
(function () {
  const raiz = document.getElementById('telon');
  if (!raiz) return;

  const caraE = raiz.querySelector('.cara-eire');
  const caraV = raiz.querySelector('.cara-verida');
  const marcoE = caraE.querySelector('.marco');
  const marcoV = caraV.querySelector('.marco');
  const costura = raiz.querySelector('.costura-viva');
  const sombra = raiz.querySelector('.sombra-telon');
  const joya = raiz.querySelector('.joya');
  const linea = raiz.querySelector('.indice-linea');
  const botonesIndice = raiz.querySelectorAll('.indice button');
  const reducido = window.matchMedia('(prefers-reduced-motion: reduce)');

  const PAUSA = 6500;      // tiempo que la escena se queda en cada casa
  const VIAJE = 1900;      // duración del deslizamiento
  const estrecho = () => raiz.clientWidth < 760;
  // Dónde se detiene la costura (fracción del ancho): Eire ocupa la escena con la costura a la derecha.
  function posicion(casa) {
    if (casa === 'ambas') return 0.5;
    const fondo = estrecho() ? 0.13 : 0.16;
    return casa === 'eire' ? 1 - fondo : fondo;
  }

  // Curva suave de entrada y salida (como un telón pesado).
  const suave = t => t < 0.5 ? 16 * t ** 5 : 1 - Math.pow(-2 * t + 2, 5) / 2;

  const st = {
    x: 0.5, casa: 'ambas', viaje: null, arrastre: null,
    asomo: 0, asomoMeta: 0,
    progreso: 1 - 1700 / PAUSA,   // la primera vez espera solo 1,7 s enseñando las dos casas
    quietoHasta: 0, encima: false
  };

  // ---------- Frases ----------
  function prepararFrases(cara) {
    const el = cara.querySelector('.frase');
    return { el, lista: JSON.parse(el.dataset.frases), i: 0, reloj: 0 };
  }
  const frases = { eire: prepararFrases(caraE), verida: prepararFrases(caraV) };
  function siguienteFrase(f) {
    f.i = (f.i + 1) % f.lista.length;
    f.el.textContent = '';
    f.lista[f.i].split('\n').forEach(l => { const s = document.createElement('span'); s.textContent = l; f.el.appendChild(s); });
  }

  // ---------- Ir a una casa ----------
  function ir(casa, inmediato) {
    st.casa = casa;
    raiz.dataset.casa = casa === 'ambas' ? 'eire' : casa;
    botonesIndice.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.ir === casa)));
    const destino = posicion(casa);
    if (inmediato || reducido.matches) { st.x = destino; st.viaje = null; }
    else st.viaje = { desde: st.x, hasta: destino, t0: performance.now(), dur: VIAJE * Math.min(1, 0.45 + Math.abs(destino - st.x) * 1.1) };
    st.progreso = 0;
  }
  const otra = () => st.casa === 'eire' ? 'verida' : 'eire';
  const tocado = (ms = 12000) => { st.quietoHasta = performance.now() + ms; raiz.classList.add('tocado'); };

  // ---------- Dibujo ----------
  function pintar() {
    const w = raiz.clientWidth;
    const x = Math.max(0, Math.min(1, st.x + st.asomo));
    const px = x * w;
    caraV.style.clipPath = 'inset(0 0 0 ' + px.toFixed(1) + 'px)';
    costura.style.transform = 'translateX(' + px.toFixed(1) + 'px)';
    sombra.style.left = px.toFixed(1) + 'px';
    // Cada foto se mantiene centrada en la parte visible de su casa.
    const wE = marcoE.offsetWidth, wV = marcoV.offsetWidth;
    marcoE.style.transform = 'translateX(' + (px / 2 - wE / 2).toFixed(1) + 'px)';
    marcoV.style.transform = 'translateX(' + ((px + w) / 2 - wV / 2).toFixed(1) + 'px)';

    // La joya repite el telón en pequeño: su hilo interior va donde va la costura.
    const xV = posicion('verida'), xE = posicion('eire');
    const t = Math.max(0, Math.min(1, (x - xV) / (xE - xV)));
    joya.style.setProperty('--t', t.toFixed(4));
    joya.style.setProperty('--corte', t > 0.015 && t < 0.985 ? '1' : '0');

    // Qué casa ocupa la escena y cuál queda al fondo.
    const umbral = estrecho() ? 0.6 : 0.45;
    for (const [cara, parte, f] of [[caraE, x, frases.eire], [caraV, 1 - x, frases.verida]]) {
      const activa = parte >= umbral;
      if (st.listo && cara.classList.contains('activa') && !activa) {
        // Cambia la frase cuando el texto ya se ha ido, para la próxima vez.
        clearTimeout(f.reloj);
        f.reloj = setTimeout(() => { if (!cara.classList.contains('activa')) siguienteFrase(f); }, 900);
      }
      cara.classList.toggle('activa', activa);
      cara.classList.toggle('menor', parte <= 0.26);
    }
    st.listo = true;
  }

  // ---------- Bucle ----------
  let visible = true, ultimo = performance.now();
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(raiz);
  function cuadro(ahora) {
    requestAnimationFrame(cuadro);
    const dt = Math.min(100, ahora - ultimo);
    ultimo = ahora;
    if (!visible) return;
    if (st.viaje) {
      const t = Math.min(1, (ahora - st.viaje.t0) / st.viaje.dur);
      st.x = st.viaje.desde + (st.viaje.hasta - st.viaje.desde) * suave(t);
      if (t >= 1) st.viaje = null;
    } else if (st.arrastre) {
      st.x += (st.arrastre.meta - st.x) * 0.3;
    }
    st.asomo += (st.asomoMeta - st.asomo) * 0.08;

    // Avance automático: solo si nadie está mirando con el ratón encima ni tocando.
    const automatico = !reducido.matches && !st.arrastre && !st.viaje && !st.encima && ahora > st.quietoHasta;
    if (automatico) {
      st.progreso += dt / PAUSA;
      if (st.progreso >= 1) ir(st.casa === 'ambas' ? 'eire' : otra());
    }
    const p = st.casa === 'ambas' || st.viaje ? 0 : Math.min(1, st.progreso).toFixed(3);
    linea.style.setProperty('--p', p);
    joya.style.setProperty('--p', p);
    pintar();
  }
  // En el móvil no cabe enseñar las dos casas a la vez: empieza directamente en Eire.
  if (estrecho()) { caraV.classList.remove('activa'); ir('eire', true); st.progreso = 0.25; }
  else ir('ambas', true);
  requestAnimationFrame(cuadro);
  window.addEventListener('resize', () => { if (!st.viaje && !st.arrastre) st.x = posicion(st.casa); });

  // ---------- Manos ----------
  joya.addEventListener('pointerdown', e => {
    joya.setPointerCapture(e.pointerId);
    const r = raiz.getBoundingClientRect();
    st.viaje = null;
    st.arrastre = { id: e.pointerId, meta: st.x, x0: e.clientX, movido: 0, r };
    tocado();
  });
  joya.addEventListener('pointermove', e => {
    const d = st.arrastre;
    if (!d || d.id !== e.pointerId) return;
    d.meta = Math.max(0.06, Math.min(0.94, (e.clientX - d.r.left) / d.r.width));
    d.movido = Math.max(d.movido, Math.abs(e.clientX - d.x0));
  });
  const soltar = e => {
    const d = st.arrastre;
    if (!d || d.id !== e.pointerId) return;
    st.arrastre = null;
    tocado();
    if (d.movido < 5) { ir(st.casa === 'ambas' ? 'eire' : otra()); return; }
    ir(st.x >= 0.5 ? 'eire' : 'verida');
  };
  joya.addEventListener('pointerup', soltar);
  joya.addEventListener('pointercancel', soltar);
  joya.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); ir('verida'); tocado(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); ir('eire'); tocado(); }
  });
  joya.addEventListener('click', e => { if (e.detail === 0) { ir(st.casa === 'ambas' ? 'eire' : otra()); tocado(); } });

  // En el móvil: deslizar el dedo por la portada cambia de casa (el gesto vertical sigue haciendo scroll).
  let dedo = null;
  raiz.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' || e.target.closest('.joya')) return;
    dedo = { id: e.pointerId, x: e.clientX, y: e.clientY, t: performance.now() };
  });
  raiz.addEventListener('pointerup', e => {
    if (!dedo || dedo.id !== e.pointerId) return;
    const dx = e.clientX - dedo.x, dy = e.clientY - dedo.y, rapido = performance.now() - dedo.t < 700;
    dedo = null;
    if (rapido && Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.4) { ir(dx < 0 ? 'verida' : 'eire'); tocado(); }
  });
  raiz.addEventListener('pointercancel', () => { dedo = null; });

  raiz.querySelectorAll('[data-ir]').forEach(b => b.addEventListener('click', () => { ir(b.dataset.ir); tocado(); }));

  // Con el ratón encima la escena espera; al acercarse a la casa del fondo, se asoma un poco.
  raiz.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') st.encima = true; });
  raiz.addEventListener('pointerleave', () => { st.encima = false; st.asomoMeta = 0; });
  raiz.addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse' || st.arrastre) return;
    const r = raiz.getBoundingClientRect();
    const u = (e.clientX - r.left) / r.width;
    const enFondoV = st.casa === 'eire' && u > st.x;
    const enFondoE = st.casa === 'verida' && u < st.x;
    st.asomoMeta = reducido.matches ? 0 : enFondoV ? -0.035 : enFondoE ? 0.035 : 0;
  });

  // Con el teclado, entrar en una casa la abre.
  caraE.addEventListener('focusin', e => { if (!e.target.classList.contains('rotulo') && st.casa !== 'eire') { ir('eire'); tocado(20000); } });
  caraV.addEventListener('focusin', e => { if (!e.target.classList.contains('rotulo') && st.casa !== 'verida') { ir('verida'); tocado(20000); } });
})();
