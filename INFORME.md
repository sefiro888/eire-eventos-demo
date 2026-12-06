# Eire Eventos + Estudio Vérida: informe para la demo

Revisado el 5 de diciembre de 2026.

## Quién es

**Laura Leal**. Nació en Barcelona, vive en Galicia y tiene "el corazón en Escocia". Se formó como wedding planner en Clouds Academy y antes trabajó como administrativa y comercial.

Tiene dos marcas que funcionan a la vez, con el mismo teléfono (+34 663 43 55 48) y el mismo email (eventoseire@gmail.com):

| | Eire Eventos (desde 2017) | Estudio Vérida (desde octubre de 2025) |
|---|---|---|
| Qué es | Wedding planner de lujo y eventos de empresa | Estrategia de marca y negocio para pymes, dirección creativa, eventos boutique, mentorías y asistencia virtual u office management |
| Logo | Monograma "E" dorado ornamentado | Monograma "EV" negro en estilo Didone |
| Estética | Cálida, romántica, natural (Galicia y Highlands) | Blanco y negro, editorial, sobria |
| Redes | @eireeventos (9.333 seguidores, 1.669 publicaciones), @eireedinburgh (302 publicaciones), @eire_barcelona (208), @eiremadrid, Facebook "Eire Eventos" (397 seguidores) | @studioverida (29 publicaciones), estudioverida.com (Canva) |

En 2026 Vérida ha girado hacia **"estrategia para negocios en crecimiento"**: posicionamiento, cómo venden, gestión operativa. En octubre de 2026 anunció **oficina nueva en Edimburgo**.

## Argumentos de venta (los problemas reales que tiene hoy)

1. **Su dominio antiguo eireventos.com ha caducado y redirige a un casino online de spam** (slotgacorthailand). El perfil @eire_barcelona sigue enlazándolo en la bio. Cualquier novia que pulse ese enlace acaba en esa web. Es urgente.
2. **estudioverida.com** es una sola página de Canva sin servicios detallados, sin portafolio y sin forma de contacto más allá del teléfono y el email.
3. Desde 2025 tiene un aviso de **"¡Pronto lanzaremos nuestra nueva página web!"** (studio-eire-verida.my.canva.site) y la web sigue sin salir.
4. **Confusión de marca**: seis perfiles (cuatro Instagram de Eire, uno de Vérida y Facebook), dos logos y ninguna web que explique la relación entre las dos marcas. El Instagram de Eire enlaza a estudioverida.com, que no habla de bodas.
5. Tiene muy buen material sin aprovechar: bodas en Escocia y Galicia, testimonios, prensa (destacado "Eire en Hola!" y artículo en hola.com/novias) y retratos profesionales recientes.

## La demo: 19 páginas

Es una sola web con dos "casas". Cada servicio tiene su propia página.

| Página | Qué tiene |
|---|---|
| `index.html` | Portada oficial. **En móvil (hasta 760 px de ancho) son dos mitades apiladas**: Eire en color arriba y Vérida en blanco y negro abajo; al tocar una se abre y la otra queda como banda (también se cambia deslizando arriba o abajo). **En ordenador es la variante "telón":** una costura vertical dorada se desliza de una casa a otra y se detiene unos 6 segundos en cada una. La casa del fondo queda como una franja con su nombre en vertical. En el ordenador se puede arrastrar la joya, tocarla o elegir abajo; en el móvil, tocar la joya o deslizar el dedo por la foto cambia de casa (se abre directamente en Eire, sin pasar primero por las dos a la vez). Debajo sigue la sección puente con Laura, el escaparate de servicios de cada casa, Laura, testimonio y llamada a contactar |
| `index-telon.html` | La misma portada telón, en su propia dirección (por si algún enlace la usaba) |
| `index-clasico.html` | La portada partida original (Eire en color a la izquierda, Vérida en blanco y negro a la derecha), guardada solo para comparar; no está enlazada desde ningún sitio |
| `index-apilado.html` | Las mitades apiladas solas, en su propia dirección (es la versión móvil de `index.html`) |
| `index-sellos.html` | Otra variante para móvil, no elegida: pantalla completa de una casa y dos sellos abajo para cambiar con una cortina dorada. Se guarda para comparar |
| `index-pendulo.html` | Otra variante en pruebas: la línea entre las dos casas es el cordón de un medallón que se balancea. Se descartó porque mareaba al moverse; se guarda solo para comparar. Idea inspirada en el componente "Pendulum Wipe Hero" de 21st.dev; antes de publicarla de verdad, revisar su licencia |
| `eire.html` | Inicio de Eire Eventos: servicios, Escocia y Galicia, proceso, galería, testimonios |
| `eire-diseno-decoracion.html` | Diseño y decoración |
| `eire-organizacion.html` | Organización integral |
| `eire-coordinacion.html` | Coordinación del día B |
| `eire-bodas-destino.html` | Bodas en Galicia y Escocia (lugares: pazos, Edimburgo, Highlands) |
| `eire-eventos-empresa.html` | Eventos de empresa, con el caso de las Jornadas Eire 2018 en el Pazo El Castriño |
| `eire-extras.html` | Extras y momentos previos (despedidas, beauty party, vestido) |
| `eire-bodas-reales.html` | Historias de parejas, galería de 35 fotos con filtros y visor, editorial Inefable con créditos y testimonios |
| `verida.html` | Inicio de Estudio Vérida: propuesta, servicios, para quién, método, Edimburgo |
| `verida-estrategia.html` | Estrategia y posicionamiento |
| `verida-mentorias.html` | Mentorías y dirección creativa |
| `verida-eventos-boutique.html` | Eventos boutique (con Nordés) y kits premium |
| `verida-gestion.html` | Gestión y apoyo operativo |
| `sobre-laura.html` | Su historia, por qué Eire, por qué Vérida, línea de tiempo 2017-2026, valores y equipo |
| `contacto.html` | Formulario con tres caminos (boda, empresa, marca) que abre WhatsApp o el email con el mensaje ya escrito |

Cada página de servicio sigue la misma estructura: cabecera con foto, explicación, qué incluye, cómo trabajamos paso a paso, fotos, preguntas frecuentes, servicios relacionados y un botón que lleva al formulario con el servicio ya elegido.

### Cómo verla

Las tipografías y los logos no cargan bien abriendo el archivo con doble clic. Arranca un servidor local desde la carpeta del proyecto y abre http://localhost:8765:

```powershell
python -m http.server 8765 --bind 127.0.0.1
```

### Cómo cambiar textos

Las páginas se generan con Python. No edites los `.html` a mano: edita los textos en `_generador/paginas_generales.py`, `paginas_eire.py` o `paginas_verida.py` y vuelve a generar:

```powershell
python _generador/build.py
```

Los estilos están en `css/estilo.css`, con el acabado de las secciones compartidas (pasos, citas, preguntas, otros servicios, llamada, fotos, menú y pie, cada una con su versión Eire y su versión Vérida) en `css/lujo.css`, y el comportamiento (menú, galería, formulario) en `js/main.js`. La versión anterior de una sola página está en `version-1-una-pagina.html`, por si quieres compararlas.

## Textos: de dónde salen

Todos los textos están escritos a partir de su material: la web antigua archivada, sus publicaciones de Instagram y su web actual. Hay que confirmar con ella antes de publicar:
- **Testimonios** (Estrella Rodríguez Queijas, Ana Mancebo, Juan Forján): vienen de la web antigua de 2019. Conviene pedir permiso o testimonios nuevos.
- **Historias de bodas** (T&A, G&S, R&I, P&S): vienen de la página "Bodas" de la web antigua. No he asociado fotos concretas a cada pareja porque no sé cuáles son.
- **Prensa**: hay un destacado "Eire en Hola!" y el enlace a hola.com/novias en @eireedinburgh, y el sello "Zankyou recomienda" en la web antigua. En muchas fotos etiqueta a Vogue, Hello May y otras revistas, pero etiquetar no prueba que la publicaran, así que no las he puesto.
- **Madrid**: existe la cuenta @eiremadrid, pero no he comprobado que siga activa.
- **Kits premium**: los anunció en octubre de 2025. No sé si llegó a sacarlos.
- **Detalles de las páginas de servicio que he redactado yo** a partir de cómo trabaja un wedding planner de su nivel. Son razonables, pero hay que confirmarlos con ella:
  - las preguntas frecuentes (con cuánta antelación empezar, si trabaja con sus propios proveedores o con los que elija la pareja, si viaja antes al lugar, si se pueden contratar los extras sin la boda);
  - que trabaja en español e inglés;
  - las propuestas exprés en 48 horas para cierres de año;
  - los pasos de cada servicio y lo que incluye cada uno;
  - las fechas de la línea de tiempo de "Sobre Laura" (2019 talleres, 2020 prensa, 2022 delegaciones), que salen de sus publicaciones pero no tienen fecha exacta.

## Material rescatado (carpeta assets)

| Carpeta | Contenido |
|---|---|
| `assets/web-verida/` | 116 imágenes y 8 vídeos de estudioverida.com, en alta resolución (logos EV, retratos profesionales de Laura, fotos de banco de imágenes de Canva) |
| `assets/ig-verida/` | 29 publicaciones de @studioverida (57 imágenes) + `verida_ig_posts.json` con todos los textos y fechas |
| `assets/ig-eire/` | 336 portadas de @eireeventos (640 px) + `eire_ig_grid.json` con las descripciones |
| `assets/ig-eire-hd/` | 34 fotos elegidas de @eireeventos a 1080 px |
| `assets/fb-eire/` | 433 miniaturas de Facebook (206 px; casi todas repiten lo de Instagram) |
| `assets/web-eire-antigua/` | Imágenes de eireventos.com recuperadas de archive.org (logo dorado original, retrato de Laura en Galicia, Edimburgo, pazos) |
| `img/` | Las 107 imágenes optimizadas que usa la demo |

Las fotos de Instagram y Facebook están comprimidas por las propias redes. Para la web definitiva hay que pedirle los originales y los permisos de los fotógrafos (Manu Díaz Fotografía Emotiva, Ossian Photography y otros).

Muchas imágenes de estudioverida.com son fotos de banco de Canva (escritorios, portátiles, masajes). En la demo solo he usado las suyas: retratos, logos y eventos.
