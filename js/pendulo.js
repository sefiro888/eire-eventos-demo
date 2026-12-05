/* Portada con péndulo: el cordón de un medallón separa las dos casas.
   Física: péndulo doble amortiguado (cordón + medallón girando en su anilla)
   con pasos fijos de 1/240 s. Idea del movimiento inspirada en el componente
   "Pendulum Wipe Hero" de 21st.dev; código adaptado para esta web. */
(function () {
  const raiz = document.getElementById('pendulo');
  if (!raiz) return;

  const caraE = raiz.querySelector('.cara-eire');
  const caraV = raiz.querySelector('.cara-verida');
  const sombra = raiz.querySelector('.sombra-cordon');
  const [lineaSombra, linea, lineaBrillo] = raiz.querySelectorAll('.cordon line');
  const caja = raiz.querySelector('.medallon-caja');
  const medallon = raiz.querySelector('.medallon');
  const contE = caraE.querySelector('.contenido');
  const contV = caraV.querySelector('.contenido');
  const fraseE = caraE.querySelector('.frase');
  const fraseV = caraV.querySelector('.frase');

  // ---------- Física ----------
  // Ángulos en radianes desde la vertical; positivo = medallón a la derecha.
  const F = { g: 3.4, l1: 1, l2: 0.08, m1: 1.5, m2: 1, c1: 0.17, c2: 3, mano: 70, giroMax: 1.05, tope: 900, dt: 1 / 240 };

  function acel(s, par) {
    const { g, l1, l2, m1, m2, c1, c2 } = F;
    const d = s.a1 - s.a2;
    const den = 2 * m1 + m2 - m2 * Math.cos(2 * d);
    const a1 = (-g * (2 * m1 + m2) * Math.sin(s.a1) - m2 * g * Math.sin(s.a1 - 2 * s.a2) -
      2 * Math.sin(d) * m2 * (s.w2 * s.w2 * l2 + s.w1 * s.w1 * l1 * Math.cos(d))) / (l1 * den);
    const a2 = (2 * Math.sin(d) * (s.w1 * s.w1 * l1 * (m1 + m2) + g * (m1 + m2) * Math.cos(s.a1) +
      s.w2 * s.w2 * l2 * m2 * Math.cos(d))) / (l2 * den);
    return [a1 - c1 * s.w1 + par, a2 - c2 * (s.w2 - s.w1)];
  }
  function acelMedallon(s, a1) {
    const { g, l1, l2, c2 } = F;
    const ax = l1 * (a1 * Math.cos(s.a1) - s.w1 * s.w1 * Math.sin(s.a1));
    const ay = l1 * (a1 * Math.sin(s.a1) + s.w1 * s.w1 * Math.cos(s.a1));
    return -((g + ay) * Math.sin(s.a2) + ax * Math.cos(s.a2)) / l2 - c2 * (s.w2 - s.w1);
  }
  function paso(s, par, objetivo) {
    let a1, a2;
    if (objetivo === null) [a1, a2] = acel(s, par);
    else { a1 = F.mano * (objetivo - s.a1) - 2 * Math.sqrt(F.mano) * s.w1; a2 = acelMedallon(s, a1); }
    const giro = s.a2 - s.a1, exceso = Math.abs(giro) - F.giroMax;
    if (exceso > 0) a2 -= Math.sign(giro) * (F.tope * exceso + 14 * Math.abs(s.w2 - s.w1));
    s.w1 += a1 * F.dt; s.w2 += a2 * F.dt;
    if (s.a1 > 1.2 && s.w1 > 0) s.w1 *= 0.9;
    if (s.a1 < -1.2 && s.w1 < 0) s.w1 *= 0.9;
    s.a1 += s.w1 * F.dt; s.a2 += s.w2 * F.dt;
  }
  function amplitud(s) {
    const w0 = F.g / (F.l1 + F.l2);
    const e = (s.w1 * s.w1) / (2 * w0) + (1 - Math.cos(s.a1));
    return Math.acos(Math.max(-1, 1 - e));
  }
  function impulso(s, meta) {
    const k = Math.max(-0.7, Math.min(0.9, 9 * (meta - amplitud(s))));
    return (k * s.w1) / (Math.abs(s.w1) + 0.25);
  }

  // ---------- Geometría ----------
  const anguloDesde = (p, x) => Math.atan2(x[0] - p[0], x[1] - p[1]);
  function derechaDeLinea(p, a, w, h) {
    const c = Math.cos(a), s = Math.sin(a);
    const f = q => (q[0] - p[0]) * c - (q[1] - p[1]) * s;
    const caja = [[0, 0], [w, 0], [w, h], [0, h]], out = [];
    for (let i = 0; i < 4; i++) {
      const A = caja[i], B = caja[(i + 1) % 4], fa = f(A), fb = f(B);
      if (fa >= 0) out.push(A);
      if ((fa >= 0) !== (fb >= 0)) { const t = fa / (fa - fb); out.push([A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t]); }
    }
    return out;
  }
  function abanico(p, r) {
    const as = [anguloDesde(p, [r.x0, r.y0]), anguloDesde(p, [r.x1, r.y0]), anguloDesde(p, [r.x1, r.y1]), anguloDesde(p, [r.x0, r.y1])];
    return [Math.min(...as), Math.max(...as)];
  }
  function geo(w, h) {
    const base = Math.max(0.72 * h, Math.min(1.9 * h, 1.25 * w));
    // En pantallas estrechas el medallón cuelga más alto: así tapa el texto sin salirse por el borde.
    const reposo = (w < 760 ? 0.27 : 0.42) * h;
    const py = Math.min(reposo - base, -(w / 2) / Math.tan(0.72));
    const m = Math.max(60, Math.min(96, h * 0.095, w * 0.19));
    return { p: [w / 2, py], L: reposo - py, m };
  }

  // ---------- Estado ----------
  const reducido = window.matchMedia('(prefers-reduced-motion: reduce)');
  const st = {
    s: reducido.matches ? { a1: 0, w1: 0, a2: 0, w2: 0 } : { a1: -0.2, w1: 0, a2: -0.2, w2: 0 },
    w: 0, h: 0, zE: null, zV: null,
    arrastre: null, sujeta: null, ultimoToque: -1e9, t0: performance.now(),
    armadaE: false, armadaV: false, lado: '', raton: null
  };
  const frases = el => JSON.parse(el.dataset.frases);
  const listaE = frases(fraseE), listaV = frases(fraseV);
  let iE = 0, iV = 0;

  function pintarFrase(el, texto) {
    el.textContent = '';
    texto.split('\n').forEach(l => { const s = document.createElement('span'); s.textContent = l; el.appendChild(s); });
    el.classList.remove('entra'); void el.offsetWidth; el.classList.add('entra');
  }

  function medir() {
    const r = raiz.getBoundingClientRect();
    st.w = r.width; st.h = r.height;
    const rect = el => { const b = el.getBoundingClientRect(); return { x0: b.left - r.left, y0: b.top - r.top, x1: b.right - r.left, y1: b.bottom - r.top }; };
    st.zE = rect(contE); st.zV = rect(contV);
    caja.style.setProperty('--m', geo(st.w, st.h).m.toFixed(0) + 'px');
  }
  medir();
  new ResizeObserver(medir).observe(raiz);
  if (document.fonts) document.fonts.ready.then(medir);

  // ---------- Bucle ----------
  let visible = true, ultimo = performance.now(), acumulado = 0;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(raiz);

  function caida(t) {
    if (reducido.matches) return 1;
    const u = Math.max(0, t - 0.15);
    if (u <= 0) return 0.55;
    return 0.55 + 0.45 * Math.min(1.04, 1 - Math.exp(-5.2 * u) * Math.cos(7.5 * u));
  }

  function cuadro(ahora) {
    requestAnimationFrame(cuadro);
    const dtw = Math.min(0.05, (ahora - ultimo) / 1000);
    ultimo = ahora;
    if (!visible || !st.w || !st.zE) return;
    const { w, h, s } = st;
    const { p, L, m } = geo(w, h);
    const t = (ahora - st.t0) / 1000;
    const spanE = abanico(p, st.zE), spanV = abanico(p, st.zV);

    // Balanceo solo: amplitud justa para tapar cada texto, y descanso tras 40 s sin tocarlo.
    // Sin pasar del punto en que el medallón se saldría de la pantalla.
    const tope = Math.asin(Math.min(1, (w / 2 - m * 0.55) / L));
    const meta = Math.min(tope, Math.max(-spanE[0], spanV[1]) + 0.07);
    const quieto = ahora - st.ultimoToque;
    let par = 0;
    if (!reducido.matches && !st.arrastre && st.sujeta === null && t > 1.6 && quieto > 3200 && (t < 40 || quieto < 40000)) par = impulso(s, meta);

    acumulado += dtw;
    let n = 0;
    const objetivo = st.arrastre ? st.arrastre.a : st.sujeta;
    while (acumulado >= F.dt && n < 40) { paso(s, par, objetivo); acumulado -= F.dt; n++; }
    if (n >= 40) acumulado = 0;

    // Cada casa cambia de frase solo mientras su texto está completamente tapado.
    const a = s.a1;
    if (a < spanE[0]) { if (st.armadaE) { iE = (iE + 1) % listaE.length; pintarFrase(fraseE, listaE[iE]); st.armadaE = false; } }
    else st.armadaE = true;
    if (a > spanV[1]) { if (st.armadaV) { iV = (iV + 1) % listaV.length; pintarFrase(fraseV, listaV[iV]); st.armadaV = false; } }
    else st.armadaV = true;

    // Dibujo
    const largo = L * caida(t);
    const rx = p[0] + largo * Math.sin(a), ry = p[1] + largo * Math.cos(a);
    const poli = derechaDeLinea(p, a, w, h);
    caraV.style.clipPath = poli.length ? 'polygon(' + poli.map(q => q[0].toFixed(1) + 'px ' + q[1].toFixed(1) + 'px').join(',') + ')' : 'polygon(0 0,0 0,0 0)';
    sombra.style.height = (L + h * 2).toFixed(0) + 'px';
    sombra.style.transform = 'translate(' + p[0].toFixed(1) + 'px,' + p[1].toFixed(1) + 'px) rotate(' + (-a).toFixed(5) + 'rad) translateX(-100%)';
    const bx = -0.7 * Math.cos(a), by = 0.7 * Math.sin(a);
    [[linea, 0, 0], [lineaSombra, 7, 11], [lineaBrillo, bx, by]].forEach(([ln, dx, dy]) => {
      ln.setAttribute('x1', (p[0] + dx).toFixed(1)); ln.setAttribute('y1', (p[1] + dy).toFixed(1));
      ln.setAttribute('x2', (rx + dx).toFixed(1)); ln.setAttribute('y2', (ry + dy).toFixed(1));
    });
    caja.style.transform = 'translate(' + (rx - m / 2).toFixed(1) + 'px,' + (ry - 2).toFixed(1) + 'px)';
    medallon.style.transform = 'rotate(' + (-s.a2).toFixed(4) + 'rad)';

    // El medallón enseña la cara de la casa que domina la pantalla.
    const lado = a > 0.04 ? 'eire' : a < -0.04 ? 'verida' : st.lado || 'verida';
    if (lado !== st.lado) { st.lado = lado; medallon.dataset.lado = lado; }
    if (!raiz.classList.contains('listo')) raiz.classList.add('listo');
  }
  requestAnimationFrame(cuadro);

  // ---------- Manos ----------
  const local = e => { const r = raiz.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  const tocado = () => { st.ultimoToque = performance.now(); raiz.classList.add('tocado'); };
  const empujar = (dir, cuanto) => { st.s.w1 += dir * cuanto; tocado(); };
  const haciaDonde = () => st.s.w1 !== 0 ? Math.sign(st.s.w1) : -Math.sign(st.s.a1 || 1);

  medallon.addEventListener('pointerdown', e => {
    if (!st.w) return;
    medallon.setPointerCapture(e.pointerId);
    const q = local(e), a = anguloDesde(geo(st.w, st.h).p, q);
    st.arrastre = { id: e.pointerId, a, hist: [[performance.now(), a]], movido: 0, x0: q[0], y0: q[1] };
    tocado();
  });
  medallon.addEventListener('pointermove', e => {
    const d = st.arrastre;
    if (!d || d.id !== e.pointerId) return;
    const q = local(e);
    d.a = Math.max(-1.1, Math.min(1.1, anguloDesde(geo(st.w, st.h).p, q)));
    d.movido = Math.max(d.movido, Math.hypot(q[0] - d.x0, q[1] - d.y0));
    const ahora = performance.now();
    d.hist.push([ahora, d.a]);
    while (d.hist.length > 2 && ahora - d.hist[0][0] > 90) d.hist.shift();
    tocado();
  });
  const soltar = e => {
    const d = st.arrastre;
    if (!d || d.id !== e.pointerId) return;
    st.arrastre = null;
    tocado();
    if (d.movido < 6) { empujar(haciaDonde(), 0.7); return; }
    const h0 = d.hist[0], h1 = d.hist[d.hist.length - 1], dt = (h1[0] - h0[0]) / 1000;
    if (dt > 0.008) st.s.w1 = Math.max(-3, Math.min(3, (h1[1] - h0[1]) / dt));
  };
  medallon.addEventListener('pointerup', soltar);
  medallon.addEventListener('pointercancel', soltar);
  medallon.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); empujar(e.key === 'ArrowLeft' ? -1 : 1, 0.55); }
    else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); empujar(haciaDonde(), 0.7); }
  });

  // Rozar el cordón con el ratón lo empuja un poco.
  raiz.addEventListener('pointermove', e => {
    if (st.arrastre || e.pointerType !== 'mouse' || !st.w) return;
    const { L, p } = geo(st.w, st.h);
    const q = local(e), ahora = performance.now(), prev = st.raton;
    st.raton = [q[0], q[1], ahora];
    if (!prev || ahora - prev[2] > 80) return;
    const a = st.s.a1, c = Math.cos(a), s = Math.sin(a);
    const largo = (q[0] - p[0]) * s + (q[1] - p[1]) * c;
    const lado = (q[0] - p[0]) * c - (q[1] - p[1]) * s;
    if (largo < 0 || largo > L * 1.08 || Math.abs(lado) > 26) return;
    st.s.w1 += Math.max(-0.12, Math.min(0.12, ((q[0] - prev[0]) * c - (q[1] - prev[1]) * s) / L * 1.6));
    st.ultimoToque = ahora;
  });

  // Con el teclado: al entrar en una casa, el cordón se aparta para enseñarla entera.
  const sujetarPara = cara => () => {
    if (!st.w) return;
    const p = geo(st.w, st.h).p;
    st.sujeta = cara === 'eire' ? abanico(p, st.zE)[1] + 0.08 : abanico(p, st.zV)[0] - 0.08;
  };
  caraE.addEventListener('focusin', sujetarPara('eire'));
  caraV.addEventListener('focusin', sujetarPara('verida'));
  [caraE, caraV].forEach(c => c.addEventListener('focusout', () => { st.sujeta = null; st.ultimoToque = performance.now(); }));
})();
