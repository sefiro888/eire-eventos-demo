/* Botones "Entrar en…" con aro de metal líquido.
   Adaptación a JavaScript normal del componente LiquidMetalButton (React) con @paper-design/shaders (Apache-2.0).
   El shader pinta un aro metálico de 2 px alrededor de una pastilla negra: dorado en Eire, plata en Vérida. */
import { ShaderMount, liquidMetalFragmentShader } from './vendor/paper-shaders.js';

const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
const base = { u_repetition: 4, u_softness: 0.5, u_shiftRed: 0.3, u_shiftBlue: 0.3, u_distortion: 0, u_contour: 0, u_angle: 45, u_scale: 8, u_shape: 1, u_offsetX: 0.1, u_offsetY: -0.1 };
const paletas = {
  eire: { ...base, u_shiftRed: 0.08, u_shiftBlue: 0.04, u_colorTint: [1, 0.8, 0.28, 1] },
  verida: base,
};

function montar(a) {
  if (a.dataset.metal) return;
  a.dataset.metal = '1';
  const aro = document.createElement('span');
  aro.className = 'metal-aro';
  aro.setAttribute('aria-hidden', 'true');
  a.prepend(aro);
  const casa = a.closest('.cara-eire, .mitad-eire') ? 'eire' : 'verida';
  const velocidad = quieto ? 0 : 0.6;
  const sm = new ShaderMount(aro, liquidMetalFragmentShader, paletas[casa], undefined, velocidad);
  if (!quieto) {
    a.addEventListener('mouseenter', () => sm.setSpeed?.(1.2));
    a.addEventListener('mouseleave', () => sm.setSpeed?.(0.6));
    a.addEventListener('pointerdown', () => sm.setSpeed?.(2.4));
    a.addEventListener('pointerup', () => sm.setSpeed?.(0.6));
  }
}

// Solo se enciende el shader cuando el botón está en pantalla (la otra portada queda oculta)
const botones = document.querySelectorAll('a.entrar-casa, a.entrar');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { montar(e.target); io.unobserve(e.target); } }));
  botones.forEach(b => io.observe(b));
} else {
  botones.forEach(montar);
}
