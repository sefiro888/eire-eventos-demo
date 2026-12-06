// Laura Leal · Eire Eventos y Estudio Vérida
// Comportamiento común a todas las páginas.

(function () {
  const cab = document.getElementById('cabecera');
  const tieneHeroe = document.body.dataset.heroe === 'si';
  const zonasOscuras = [...document.querySelectorAll('[data-oscuro]')];
  const flotante = document.querySelector('.flotante');

  // Cabecera: transparente sobre la foto de cabecera, sólida al bajar,
  // y oscura cuando pasa por encima de una sección negra.
  function pintarCabecera() {
    const y = window.scrollY;
    const umbral = tieneHeroe ? window.innerHeight * 0.6 : 10;
    cab.classList.toggle('solida', y > umbral || !tieneHeroe);
    const oscura = zonasOscuras.some(z => { const r = z.getBoundingClientRect(); return r.top < 70 && r.bottom > 70; });
    cab.classList.toggle('oscura', oscura);
    if (flotante) flotante.classList.toggle('visible', y > window.innerHeight * 0.9);
  }
  window.addEventListener('scroll', pintarCabecera, { passive: true });
  pintarCabecera();

  // Panel de menú en móvil
  const panel = document.getElementById('panel');
  const abrir = document.getElementById('abrir-panel');
  const cerrar = document.getElementById('cerrar-panel');
  if (panel && abrir) {
    abrir.addEventListener('click', () => { panel.classList.add('abierto'); abrir.setAttribute('aria-expanded', 'true'); cerrar.focus(); document.body.style.overflow = 'hidden'; });
    const cerrarPanel = () => { panel.classList.remove('abierto'); abrir.setAttribute('aria-expanded', 'false'); abrir.focus(); document.body.style.overflow = ''; };
    cerrar.addEventListener('click', cerrarPanel);
    panel.addEventListener('keydown', e => { if (e.key === 'Escape') cerrarPanel(); });
    panel.querySelectorAll('a').forEach(a => a.addEventListener('click', () => { document.body.style.overflow = ''; }));
  }

  // Menú grande: la foto y su leyenda cambian según el servicio que señalas
  document.querySelectorAll('.mega').forEach(m => {
    const fotos = m.querySelectorAll('.mega-foto img');
    const leyenda = m.querySelector('.mega-leyenda');
    let actual = 0;
    const elegir = (i, a) => {
      if (i === actual) return;
      actual = i;
      fotos.forEach((f, k) => f.classList.toggle('activa', k === i));
      if (leyenda) {
        leyenda.querySelector('em').textContent = a.dataset.n;
        leyenda.querySelector('span').textContent = a.dataset.f;
        leyenda.classList.remove('cambia'); void leyenda.offsetWidth; leyenda.classList.add('cambia');
      }
    };
    m.querySelectorAll('.mega-lista a').forEach(a => {
      const i = +a.dataset.i;
      a.addEventListener('mouseenter', () => elegir(i, a));
      a.addEventListener('focus', () => elegir(i, a));
    });
  });

  // Cabecera: un solo subrayado que se desliza hasta el enlace que señalas
  const marca = cab && cab.querySelector('.menu-marca');
  if (marca) {
    const tops = [...cab.querySelectorAll('.menu .top')];
    const fija = tops.find(t => t.getAttribute('aria-current') === 'page');
    const mover = t => {
      if (!t) { marca.style.setProperty('--o', 0); return; }
      const r = t.getBoundingClientRect(), rc = cab.getBoundingClientRect();
      marca.style.setProperty('--x', (r.left - rc.left) + 'px');
      marca.style.setProperty('--y', (r.bottom - rc.top - 2) + 'px');
      marca.style.setProperty('--w', r.width + 'px');
      marca.style.setProperty('--o', 1);
    };
    tops.forEach(t => {
      t.parentElement.addEventListener('mouseenter', () => mover(t));
      t.addEventListener('focus', () => mover(t));
    });
    cab.querySelector('.menu').addEventListener('mouseleave', () => mover(fija));
    const recolocar = () => mover(fija);
    window.addEventListener('resize', recolocar);
    cab.addEventListener('transitionend', e => { if (e.target === cab && e.propertyName.startsWith('padding')) recolocar(); });
    document.fonts && document.fonts.ready.then(recolocar);
    recolocar();
  }

  // Línea de lectura bajo la cabecera
  if (cab) {
    const leer = () => {
      const max = document.documentElement.scrollHeight - innerHeight;
      cab.style.setProperty('--leido', max > 0 ? (scrollY / max).toFixed(4) : 0);
    };
    window.addEventListener('scroll', leer, { passive: true });
    leer();
  }

  // Luz que sigue al ratón en las tarjetas de elección y en la ficha del servicio
  document.querySelectorAll('.eleccion a, .ficha').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect();
      el.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100) + '%');
      el.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100) + '%');
    });
  });

  // En pantallas táctiles no hay hover: la tarjeta se abre sola al llegar al centro de la pantalla
  if (matchMedia('(hover:none)').matches && 'IntersectionObserver' in window) {
    const ioE = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('activa', e.isIntersecting)), { rootMargin: '-49% 0px -49% 0px' });
    document.querySelectorAll('.eleccion a').forEach(a => ioE.observe(a));
  }

  // La ficha del servicio y la lista de lo que incluye se presentan una sola vez, al llegar a ellas
  const resumenes = document.querySelectorAll('.resumen, .revelar');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } }), { threshold: 0, rootMargin: '0px 0px -22% 0px' });
    resumenes.forEach(r => io.observe(r));
  } else {
    resumenes.forEach(r => r.classList.add('visto'));
  }

  // Portada: la línea central sigue al lado que se abre
  const portada = document.querySelector('.portada');
  if (portada) {
    const costura = portada.querySelector('.costura');
    const casaEire = portada.querySelector('.casa-eire');
    const mover = () => { costura.style.left = casaEire.getBoundingClientRect().width + 'px'; };
    let animando = false;
    const bucle = () => { mover(); if (animando) requestAnimationFrame(bucle); };
    portada.addEventListener('mouseover', () => { if (!animando) { animando = true; bucle(); } });
    portada.addEventListener('mouseleave', () => { setTimeout(() => { animando = false; mover(); }, 750); });
    window.addEventListener('resize', mover);
  }

  // Galería con visor y filtros
  const galeria = document.querySelector('.galeria');
  const visor = document.getElementById('visor');
  if (galeria && visor) {
    const vImg = visor.querySelector('img');
    const contador = visor.querySelector('.contador');
    let visibles = [], actual = 0;
    const recalcular = () => { visibles = [...galeria.querySelectorAll('button')].filter(b => !b.hidden).map(b => b.querySelector('img')); };
    const mostrar = i => {
      actual = (i + visibles.length) % visibles.length;
      vImg.src = visibles[actual].src; vImg.alt = visibles[actual].alt;
      if (contador) contador.textContent = (actual + 1) + ' de ' + visibles.length;
      if (!visor.open) visor.showModal();
    };
    galeria.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      recalcular(); mostrar(visibles.indexOf(b.querySelector('img')));
    });
    visor.querySelector('.cerrar').onclick = () => visor.close();
    visor.querySelector('.ant').onclick = () => mostrar(actual - 1);
    visor.querySelector('.sig').onclick = () => mostrar(actual + 1);
    visor.addEventListener('click', e => { if (e.target === visor) visor.close(); });
    visor.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') mostrar(actual - 1); if (e.key === 'ArrowRight') mostrar(actual + 1); });

    const filtros = document.querySelector('.filtros');
    if (filtros) {
      filtros.addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return;
        filtros.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        const f = b.dataset.filtro;
        galeria.querySelectorAll('button').forEach(g => { g.hidden = f !== 'todo' && !(g.dataset.tema || '').split(' ').includes(f); });
      });
    }
  }

  // Formulario de contacto: prepara el mensaje para WhatsApp o email
  const form = document.getElementById('formulario');
  if (form) {
    const etiquetaDetalle = document.getElementById('detalle-label');
    const servicio = document.getElementById('servicio');
    const btnWa = document.getElementById('btn-wa');
    const aviso = document.getElementById('aviso');
    const etiquetas = { boda: 'Fecha y lugar aproximados', empresa: 'Empresa y fecha aproximada', marca: 'Tu negocio o marca' };
    const asuntos = { boda: 'Quiero organizar mi boda', empresa: 'Quiero organizar un evento de empresa', marca: 'Quiero trabajar mi marca con Estudio Vérida' };
    const opcionesServicio = {
      boda: ['Todavía no lo sé', 'Diseño y decoración', 'Organización integral', 'Coordinación del día B', 'Boda de destino en Escocia o Galicia', 'Extras: despedidas, beauty party, vestido'],
      empresa: ['Todavía no lo sé', 'Presentación o lanzamiento', 'Desfile o colección', 'Cierre de año', 'Jornadas o congreso'],
      marca: ['Todavía no lo sé', 'Estrategia y posicionamiento', 'Mentorías y dirección creativa', 'Evento boutique o experiencia de marca', 'Gestión y apoyo operativo']
    };
    const pintarServicios = (t, elegido) => {
      servicio.innerHTML = opcionesServicio[t].map(o => `<option${o === elegido ? ' selected' : ''}>${o}</option>`).join('');
    };
    const actualizar = elegido => {
      const t = form.tipo.value;
      etiquetaDetalle.textContent = etiquetas[t];
      pintarServicios(t, elegido);
      btnWa.style.background = t === 'marca' ? '#000' : '';
      btnWa.style.borderColor = t === 'marca' ? '#000' : '';
    };
    // Preselección desde la URL: contacto.html?tipo=boda&servicio=Coordinación del día B
    const params = new URLSearchParams(location.search);
    const tipo = params.get('tipo');
    if (tipo && form.querySelector(`input[value="${tipo}"]`)) form.querySelector(`input[value="${tipo}"]`).checked = true;
    actualizar(params.get('servicio'));
    form.addEventListener('change', e => { if (e.target.name === 'tipo') actualizar(); });

    const componer = () => {
      const t = form.tipo.value;
      const n = form.nombre.value.trim(), d = form.detalle.value.trim(), m = form.mensaje.value.trim(), s = servicio.value;
      const frase = asuntos[t].charAt(0).toLowerCase() + asuntos[t].slice(1);
      let texto = `Hola Laura, ${frase}.`;
      if (n) texto += `\nMe llamo ${n}.`;
      if (s && s !== 'Todavía no lo sé') texto += `\nMe interesa: ${s}.`;
      if (d) texto += `\n${etiquetas[t]}: ${d}`;
      if (m) texto += `\n\n${m}`;
      return { asunto: asuntos[t], texto };
    };
    const validar = () => {
      if (!form.nombre.value.trim()) { aviso.textContent = 'Escribe tu nombre para que Laura sepa quién le escribe.'; form.nombre.focus(); return false; }
      aviso.textContent = 'Se abrirá WhatsApp o tu correo con el mensaje ya escrito.'; return true;
    };
    form.addEventListener('submit', e => {
      e.preventDefault(); if (!validar()) return;
      window.open('https://wa.me/34663435548?text=' + encodeURIComponent(componer().texto), '_blank', 'noopener');
    });
    document.getElementById('btn-mail').addEventListener('click', () => {
      if (!validar()) return;
      const { asunto, texto } = componer();
      location.href = 'mailto:eventoseire@gmail.com?subject=' + encodeURIComponent(asunto) + '&body=' + encodeURIComponent(texto);
    });
  }
})();
