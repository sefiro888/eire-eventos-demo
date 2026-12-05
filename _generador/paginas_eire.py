# -*- coding: utf-8 -*-
"""Páginas de Eire Eventos: inicio de la casa y sus servicios."""
from plantilla import *

MIGA_E = [("Inicio", "index.html"), ("Eire Eventos", "eire.html")]

GALERIA_COMPLETA = [
    ("eire-highlands", "Novios en las Highlands", "escocia"),
    ("eire-mesa-otono", "Mesa de banquete con decoración de otoño", "detalles"),
    ("eire-bosque", "Novia con cola larga en un bosque", "naturaleza"),
    ("eire-luces", "Novios bajo guirnaldas de luces", "noche"),
    ("eire-escocia-casa", "Novios frente a una casa blanca en Escocia", "escocia"),
    ("eire-flores", "Gran arreglo floral colgante", "detalles"),
    ("eire-nueva-york", "Postboda en Nueva York", "novios"),
    ("eire-claustro", "Novios en un claustro de piedra", "novios"),
    ("eire-velas", "Rincón con velas y flores", "detalles"),
    ("eire-lago", "Novios paseando junto a un lago", "naturaleza"),
    ("eire-ventana", "Novia de espaldas frente a una ventana", "novios"),
    ("eire-mesa-pampas", "Mesa con plumas de pampa", "detalles"),
    ("eire-silueta", "Silueta de los novios en la puerta", "noche"),
    ("eire-mar", "Vestido de novia frente al mar", "novios"),
    ("eire-banquete-pinar", "Banquete al aire libre en un pinar", "naturaleza detalles"),
    ("eire-noche", "Beso de los novios de noche", "noche"),
    ("eire-velo", "Novia con el vestido al viento", "naturaleza novios"),
    ("eire-edimburgo", "Novios en una calle de Edimburgo", "escocia"),
    ("eire-piedra", "Novia junto a un muro de piedra al atardecer", "novios"),
    ("eire-escocia-abrazo", "Novios abrazados en Escocia", "escocia"),
    ("eire-escocia-novia", "Novia con el viento en el pelo", "escocia"),
    ("eire-pareja", "Pareja abrazada", "novios"),
    ("eire-baile", "Primer baile bajo una lámpara de flores secas", "noche"),
    ("eire-mesa-negra", "Mesa en negro con velas altas", "detalles noche"),
    ("eire-flores-mesa", "Centro de mesa con flores de otoño", "detalles"),
    ("eire-mesa-dulce", "Mesa dulce con espejos dorados", "detalles"),
    ("eire-regalos", "Detalles para los invitados", "detalles"),
    ("eire-ramo-mesa", "Rincón de bienvenida con espejo", "detalles"),
    ("eire-sillon", "Sillón chester bajo un arco de flores", "detalles"),
    ("eire-detalle-mesa", "Mesa con flores en tonos rosa", "detalles"),
    ("eire-comedor", "Salón preparado con pampas", "detalles"),
    ("eire-pazo-jardin", "Banquete bajo una pérgola de pazo", "naturaleza"),
    ("eire-banquete-noche", "Banquete de noche con mesa larga", "noche detalles"),
    ("eire-ninos", "Niños de arras celebrando", "novios"),
    ("editorial-tiara", "Editorial Inefable", "novios"),
]
FILTROS = [("todo", "Todas"), ("escocia", "Escocia"), ("naturaleza", "Al aire libre"), ("novios", "Novios"), ("detalles", "Detalles y decoración"), ("noche", "De noche")]

TESTIMONIOS = """
<section class="voces mas-aire" aria-labelledby="voces-titulo">
  <div class="envoltorio">
    <h2 class="titulo t-l" id="voces-titulo">Lo que dicen de Eire</h2>
    <div class="voces-grid revelar">
      <figure><blockquote>«Cada movimiento ha sido supervisado con mucho mimo. No hubiese sido posible si quien llevase el timón del barco no hubieses sido tú.»</blockquote><figcaption>Estrella Rodríguez Queijas</figcaption></figure>
      <figure><blockquote>«Su organización y su pasión por lo que hace. Ella misma transmite esa pasión por todo lo que hace.»</blockquote><figcaption>Ana Mancebo</figcaption></figure>
      <figure><blockquote>«Excelente profesional y mejor persona. Un placer trabajar contigo.»</blockquote><figcaption>Juan Forján</figcaption></figure>
    </div>
    <div class="prensa"><p>Nuestras bodas han salido en</p><strong>¡Hola! Novias</strong><strong>Zankyou</strong><p>y en blogs de bodas nacionales</p></div>
  </div>
</section>"""

HISTORIAS = """
<div class="historias revelar">
  <article class="historia"><p class="iniciales">T&amp;A</p><p class="lugar">Monasterio de Samos y Pazo de Treilán, Lugo</p>
    <p>Una boda preciosa y elegante con inspiración en los bosques gallegos. Se casaron en el Monasterio de Samos y lo celebraron en el Pazo de Treilán con el catering Josmaga.</p><p class="credito">Fotografía: Manu Díaz, Fotografía Emotiva</p></article>
  <article class="historia"><p class="iniciales">G&amp;S</p><p class="lugar">Boda íntima y postboda en Nueva York</p>
    <p>Querían una boda muy suya, algo íntimo en lo que se vieran reflejados. Sus amigos pusieron el toque personal vestidos de los Vengadores, y después nos dejaron a todos alucinados con su postboda en Nueva York.</p><p class="credito">Fotografía: Manu Díaz, Fotografía Emotiva</p></article>
  <article class="historia"><p class="iniciales">R&amp;I</p><p class="lugar">Un antes y un después para Eire</p>
    <p>Una novia tremendamente especial y una boda cuidada en cada detalle. Nos dio muchísimas alegrías: la publicaron blogs de bodas nacionales muy importantes.</p><p class="credito">Fotografía: Manu Díaz, Fotografía Emotiva</p></article>
  <article class="historia"><p class="iniciales">P&amp;S</p><p class="lugar">Con vistas al mar</p>
    <p>Una boda totalmente personalizada con su entorno y su modo de vida: el campo, su pueblo y su gente. Con unos invitados increíbles que la hicieron inolvidable.</p><p class="credito">Fotografía: Afiestra</p></article>
</div>"""


def eire_inicio():
    servicios = "".join(
        f'<li><a href="{s}.html"><h3>{n}</h3><p>{f}</p><span class="mas">Ver servicio</span></a></li>' for s, n, f, _ in SERV_EIRE)
    servicios += '<li><a href="eire-bodas-reales.html"><h3>Bodas reales</h3><p>Historias, galería y la editorial Inefable.</p><span class="mas">Ver bodas</span></a></li>'
    gal = galeria(GALERIA_COMPLETA[:9])
    cuerpo = f"""
<section class="eire-apertura" aria-labelledby="eire-titulo">
  <div class="foto"><img src="img/eire-escocia-abrazo.jpg" alt="Novios abrazados frente a una casa de piedra en Escocia"></div>
  <div class="texto">
    <img class="logo" src="img/logo-eire.png" alt="Eire Eventos">
    <h1 class="titulo t-xl" id="eire-titulo">Bodas que se sienten. Eventos que se recuerdan.</h1>
    <p>En Eire Eventos tratamos cada boda como un proyecto único y exclusivo. Diseñamos, coordinamos y organizamos con sumo cuidado cada detalle para que vuestra boda o vuestro evento sea personalizado y único.</p>
    <p>Lo cuidamos todo con intención: la estética, el ritmo, la luz. Y también lo que no se ve pero se percibe: los aromas, el entorno, la atmósfera.</p>
    <p class="cita-propia">Os podemos asegurar que lo organizamos y disfrutamos como si fuera nuestro.</p>
  </div>
</section>

<section class="mas-aire">
  <div class="envoltorio servicios-dos">
    <div>
      <h2 class="titulo t-l">Qué hacemos por vosotros</h2>
      <p class="suave" style="margin-top:1.2rem;max-width:42ch">Podéis contar con nosotras para todo el camino o solo para la parte que necesitéis. Siempre con un plan B preparado, porque aquí no se deja nada al azar.</p>
      <p class="suave" style="margin-top:1rem;max-width:42ch">Toca cualquier servicio para ver todo lo que incluye.</p>
    </div>
    <ul class="servicios-lista">{servicios}</ul>
  </div>
</section>

<section class="escocia" aria-labelledby="escocia-titulo">
  <img src="img/eire-escocia-novia.jpg" alt="Novia con el viento en el pelo en un paisaje de Escocia" loading="lazy">
  <div class="envoltorio">
    <h2 class="titulo t-xl" id="escocia-titulo">De los pazos gallegos a las Highlands</h2>
    <p>Eire significa raíces celtas. Por eso organizamos bodas en Galicia y también en Escocia, donde tenemos un pedacito del corazón, proveedores maravillosos y lugares de cuento.</p>
    <ul class="sedes" aria-label="Dónde trabajamos"><li>Galicia</li><li>Barcelona</li><li>Madrid</li><li>Edimburgo</li><li>Escocia</li><li>Cualquier lugar del mundo</li></ul>
    <p style="margin-top:2rem"><a class="btn btn-sec" style="color:#fff;border-color:rgba(255,255,255,.7)" href="eire-bodas-destino.html">Descubre las bodas de destino</a></p>
  </div>
</section>

{pasos("Así trabajamos", [
    ("Nos conocemos", "Nos contáis cómo sois y cómo imagináis el día. Sin prisa y las veces que haga falta."),
    ("Diseñamos el hilo", "Estilo, colores y concepto. Una idea que acompaña a toda la boda y habla de vosotros."),
    ("Elegimos con vosotros", "Lugar y proveedores ajustados a vuestro presupuesto, entre profesionales que conocemos bien."),
    ("Vivís el día", "Coordinamos todo en directo. Vosotros solo disfrutáis con vuestra familia y amigos."),
])}

<section class="mas-aire sin-arriba" aria-labelledby="galeria-titulo">
  <div class="envoltorio">
    <div class="cabeza-seccion"><h2 class="titulo t-l" id="galeria-titulo">Bodas Eire</h2><a class="enlace-flecha" href="eire-bodas-reales.html">Ver todas las bodas e historias</a></div>
    {gal}
  </div>
</section>

<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <div class="cabeza-seccion"><h2 class="titulo t-l">Historias que guardamos</h2><a class="enlace-flecha" href="eire-bodas-reales.html">Leer más historias</a></div>
    {HISTORIAS}
  </div>
</section>

<section class="mas-aire" style="background:var(--niebla)">
  <div class="envoltorio empresa-grid">
    <div class="empresa-texto">
      <h2 class="titulo t-l">Eventos de empresa con la misma delicadeza</h2>
      <p>Presentaciones de producto, lanzamientos de marca, nuevas colecciones, cierres de año y jornadas. Nos encargamos de la organización, el diseño y la coordinación de manera especial y profesional.</p>
      <ul><li>Presentaciones y lanzamientos</li><li>Desfiles y nuevas colecciones</li><li>Cierres de año y celebraciones de equipo</li><li>Jornadas, networking y congresos</li></ul>
      <p><a class="btn" href="eire-eventos-empresa.html">Ver eventos de empresa</a></p>
    </div>
    <div class="empresa-fotos">
      <img class="ancha" src="img/empresa-invernadero.jpg" alt="Evento con invitados en un invernadero con lámpara de araña" loading="lazy">
      <img class="alta" src="img/empresa-mesa.jpg" alt="Mesa larga preparada para una cena" loading="lazy">
      <img class="alta" src="img/empresa-noche.jpg" alt="Invitados conversando en un evento de noche" loading="lazy">
    </div>
  </div>
</section>
{TESTIMONIOS}
{llamada("¿Empezamos a imaginar vuestro día?", "Contadnos la fecha, el lugar que soñáis o solo una idea. Os respondemos personalmente.", "boda", foto="eire-banquete-noche")}
"""
    return documento("Eire Eventos | Wedding planner y eventos de lujo en Galicia, Barcelona y Escocia",
                     "Eire Eventos diseña, organiza y coordina bodas y eventos de empresa en Galicia, Barcelona, Madrid y Escocia.",
                     cuerpo, "eire", True, "eire", galeria=True)


def diseno():
    c = heroe("eire-flores", "Gran arreglo floral colgante sobre una mesa de banquete", MIGA_E + [("Diseño y decoración", "")],
              "Diseño y decoración", "Una boda bonita no es la que tiene más cosas. Es la que se parece a vosotros.")
    c += intro(
        "Sabemos la importancia de la decoración, de los espacios y del cuidado de los detalles. Por eso nos rodeamos de diseñadores que colaboran con nosotras para adaptar la decoración de vuestra boda a vuestra personalidad y a lo que os gusta.",
        ["Partimos de vuestra historia y la convertimos en un hilo conductor: un estilo, una paleta de color y una atmósfera que se repite, con matices, en cada rincón. De la ceremonia al último baile.",
         "Nos encantan las bodas en contacto con la naturaleza, los bosques gallegos, los pazos y la elegancia sutil de lo celta. Pero no tenemos un estilo cerrado: el estilo es el vuestro."],
        [("Para quién", "Parejas que quieren una boda con identidad propia"), ("Qué incluye", "Concepto, propuestas por espacios y montaje"),
         ("Dónde", "Galicia, Barcelona, Madrid, Escocia y destino"), ("Se combina con", "Organización integral o coordinación del día B")],
        "Pedir propuesta de diseño", "contacto.html?tipo=boda&amp;servicio=Dise%C3%B1o%20y%20decoraci%C3%B3n")
    c += incluye("Qué incluye este servicio", [
        ("Todo el tiempo que haga falta", "La cantidad de reuniones y el tiempo necesario para diseñar vuestra boda. No trabajamos con un número cerrado de citas."),
        ("Estilo y paleta de color", "Os asesoramos en la búsqueda de un estilo o una temática y de la paleta cromática que mejor os representa."),
        ("Un hilo conductor", "Definimos la idea que acompañará toda la boda, para que cada elemento cuente la misma historia."),
        ("Propuestas por espacios", "Diseño y decoración de todos los rincones acordados, adaptándonos a materiales según vuestro presupuesto."),
        ("Montaje el día de la boda", "Montamos todos los rincones y espacios acordados para que lo encontréis tal y como lo imaginasteis."),
        ("Diseñadores de confianza", "Floristas, mobiliario, vajilla, papelería y mesa dulce: profesionales con los que llevamos años trabajando."),
    ], foto=('eire-flores-mesa', 'Mesa de boda decorada con flores'))
    c += fotos("trio", [("eire-mesa-pampas", "Mesa con plumas de pampa y botellas"), ("eire-velas", "Rincón con velas y flores"), ("eire-mesa-negra", "Mesa en negro con velas altas")])
    c += incluye("Los rincones que diseñamos", [
        ("La ceremonia", "El altar, el pasillo, las flores y la llegada de los invitados. El primer momento que todos recordarán."),
        ("El cóctel", "Espacios para conversar, rincones de bebidas y detalles que invitan a quedarse."),
        ("El banquete", "Mesas, centros, mantelería, vajilla, iluminación y la distribución de los invitados."),
        ("Mesa dulce y detalles", "Mesas dulces, regalos para invitados y pequeños gestos que se llevan a casa."),
        ("Bienvenida y seating", "Carteles, espejos, papelería y el rincón donde cada invitado encuentra su sitio."),
        ("Photocall y rincones", "Espacios pensados para la foto: arcos de flores, sillones, luces y escenografía."),
    ], "Cada boda es distinta. Estos son los espacios que solemos trabajar, pero diseñamos lo que vuestra boda necesite.", foto=('eire-banquete-pinar', 'Banquete de boda al aire libre'))
    c += fotos("duo", [("eire-mesa-dulce", "Mesa dulce con espejos dorados"), ("eire-sillon", "Sillón chester bajo un arco de flores")])
    c += pasos("Cómo diseñamos vuestra boda", [
        ("Escucharos", "Cómo os conocisteis, qué os gusta, qué lugares os inspiran. De ahí sale todo."),
        ("Moodboard y paleta", "Os presentamos el concepto, los colores y las referencias visuales."),
        ("Propuesta por espacios", "Bajamos la idea a cada rincón, con materiales y presupuesto."),
        ("Montaje", "Lo montamos todo el día de la boda para que solo tengáis que llegar y emocionaros."),
    ])
    c += cita("Ponemos el corazón en cada detalle, en cada rincón, y nos esforzamos para que ese día simplemente todo sea perfecto.", "Laura Leal, Eire Eventos", musgo=True)
    c += faq([
        ("¿Podemos contratar solo el diseño y la decoración?", "Sí. Puede ser un servicio independiente o combinarse con la organización integral o con la coordinación del día B."),
        ("¿Trabajáis con un estilo concreto?", "No. Hemos hecho bodas inspiradas en los bosques gallegos, bodas clásicas en pazos y bodas muy personales. Partimos siempre de vosotros."),
        ("¿Se adapta a nuestro presupuesto?", "Sí. Las propuestas de diseño se adaptan a materiales según vuestro presupuesto, y os explicamos qué aporta cada opción."),
        ("¿Quién monta la decoración?", "Nosotras nos encargamos del montaje de todos los rincones y espacios acordados, junto a los proveedores."),
    ])
    c += relacionados(["eire-organizacion", "eire-coordinacion", "eire-bodas-reales"])
    c += llamada("¿Diseñamos juntos vuestra boda?", "Contadnos qué os inspira, aunque sea una foto o una palabra.", "boda", "Diseño y decoración", foto="eire-flores")
    return documento("Diseño y decoración de bodas | Eire Eventos", "Diseño y decoración de bodas a medida: estilo, paleta, hilo conductor y montaje de cada rincón.", c, "eire", True, "eire")


def organizacion():
    c = heroe("eire-bosque", "Novia con cola larga en un bosque", MIGA_E + [("Organización integral", "")],
              "Organización integral", "Comprendemos la falta de tiempo y lo estresante que puede ser organizar una boda. Por eso este es nuestro fuerte.")
    c += intro(
        "Os ayudamos a crear una boda única y exclusiva acorde a vuestros gustos, y nos tendréis a vuestro lado en todo momento, encargándonos de todo. Vosotros solo tendréis que preocuparos de disfrutar.",
        ["Una wedding planner aporta algo que es difícil conseguir solos: una amplia cartera de proveedores. Restaurantes, catering, pazos, masías, fincas, fotógrafos, floristerías, peluqueras, maquilladoras, ateliers de novia y un largo etcétera.",
         "Eso nos permite ofreceros justo lo que estáis buscando sin el trabajo y el tiempo que os supondría hacerlo vosotros. Y estar al día en tendencias, decoración y diseño para que cada proveedor que colabore también lo esté."],
        [("Para quién", "Parejas que quieren disfrutar del camino, no sufrirlo"), ("Qué incluye", "Lugar, proveedores, diseño, presupuesto y el día B"),
         ("Plan B", "Siempre preparado, con el mismo nivel de disfrute"), ("Dónde", "Galicia, Barcelona, Madrid, Escocia y destino")],
        "Quiero organizar mi boda", "contacto.html?tipo=boda&amp;servicio=Organizaci%C3%B3n%20integral")
    c += incluye("De qué nos encargamos", [
        ("El lugar perfecto", "Pazos, fincas, masías, castillos o el rincón que imagináis. Os proponemos opciones y os acompañamos a verlas."),
        ("Proveedores a vuestra medida", "Fotografía, vídeo, catering, flores, música, belleza y atelier. Elegimos con vosotros entre profesionales que conocemos bien."),
        ("Presupuesto y calendario", "Ordenamos el presupuesto y el calendario de pagos y decisiones para que nada os pille por sorpresa."),
        ("Diseño y decoración", "Un concepto propio y un hilo conductor para toda la boda, del que nos encargamos de principio a fin."),
        ("Un plan B de verdad", "Nos encantan las bodas al aire libre. Por eso el plan B está siempre disponible, garantizando el mismo nivel de disfrute y seguridad."),
        ("La coordinación del día", "El día B estamos allí para que todo salga perfecto y vosotros solo disfrutéis."),
    ], foto=('lugar-pazo', 'Pazo gallego'))
    c += fotos("duo", [("eire-pazo-jardin", "Banquete bajo una pérgola de pazo"), ("eire-lago", "Novios paseando junto a un lago")])
    c += pasos("El camino hasta el día B", [
        ("Primera reunión", "Nos conocemos y nos contáis cómo imagináis vuestra boda."),
        ("Propuesta", "Os presentamos cómo la organizaríamos y un presupuesto claro."),
        ("Lugar y proveedores", "Visitamos espacios y elegimos juntos a cada profesional."),
        ("Diseño y preparativos", "Concepto, decoración, invitados, horarios y detalles."),
        ("El día B", "Coordinamos todo en directo, de la ceremonia al baile."),
    ])
    c += """
<section class="mas-aire sin-arriba">
  <div class="envoltorio faq-grid">
    <div><h2 class="titulo t-l">Profesionales con los que hemos trabajado</h2><p class="suave" style="margin-top:1rem">Una boda es un trabajo en equipo. Estos son algunos de los nombres que nos han acompañado en bodas y editoriales.</p></div>
    <ul class="creditos" style="margin-top:0">
      <li><span>Fotografía</span>Manu Díaz, Fotografía Emotiva</li>
      <li><span>Fotografía</span>Ossian Photography</li>
      <li><span>Fotografía</span>Afiestra</li>
      <li><span>Vídeo</span>Maiky Iglesias</li>
      <li><span>Vestidos de novia</span>Tul Novias</li>
      <li><span>Tocados</span>Martina Dorta</li>
      <li><span>Belleza</span>Salón de Belleza Ana Mancebo</li>
      <li><span>Peluquería</span>Forján Peluqueros</li>
      <li><span>Floristería</span>Adriá Floreria</li>
      <li><span>Lugar</span>Pazo de Sergude</li>
      <li><span>Lugar</span>Palacio del Carmen</li>
      <li><span>Lugar</span>Pazo de San Lorenzo</li>
    </ul>
  </div>
</section>"""
    c += cita("Organizar vuestra boda y cuidar cada detalle es un auténtico placer, me hace feliz.", "Laura Leal, Eire Eventos", musgo=True)
    c += faq([
        ("¿De verdad merece la pena contratar una wedding planner?", "Hasta que no te embarcas en la organización de tu boda no te das cuenta de todo lo que conlleva. Con la ayuda de los tuyos se puede, claro, pero una wedding planner aporta proveedores, criterio, tiempo y la tranquilidad de que alguien resuelve los problemas sin que lo notéis."),
        ("¿Con cuánta antelación conviene empezar?", "Cuanto antes, más opciones de lugar y de proveedores en la fecha que queréis. Aun así, escribidnos aunque la fecha esté cerca: lo vemos juntos."),
        ("¿Organizáis bodas pequeñas o íntimas?", "Sí. Algunas de nuestras bodas favoritas han sido íntimas y muy personales, como la de G&amp;S."),
        ("¿Qué pasa si llueve?", "Siempre hay un plan B preparado. Los pazos y fincas con los que trabajamos tienen espacios listos para que el tiempo no sea un impedimento."),
        ("¿Podemos elegir nosotros algún proveedor?", "Por supuesto. Os proponemos los que mejor encajan con vuestra boda, y si ya tenéis alguno en mente, lo integramos en el equipo."),
    ])
    c += relacionados(["eire-diseno-decoracion", "eire-coordinacion", "eire-bodas-destino"])
    c += llamada("Contadnos cómo la imagináis", "Os ayudamos a convertir esa idea en vuestro día, sin estrés y sin olvidar nada.", "boda", "Organización integral", foto="eire-carpa")
    return documento("Organización integral de bodas | Eire Eventos", "Wedding planner: organización integral de bodas en Galicia, Barcelona, Madrid y Escocia.", c, "eire", True, "eire")


def coordinacion():
    c = heroe("eire-luces", "Novios bajo guirnaldas de luces por la noche", MIGA_E + [("Coordinación del día B", "")],
              "Coordinación del día B", "El día B es un día para que disfrutéis con vuestra familia y amigos. Así que la coordinación de todo es nuestra responsabilidad.")
    c += intro(
        "Coordinamos a los proveedores, los tiempos y cada detalle para que todo salga perfecto. Si algo surge, lo solucionamos sin que altere el curso de la boda. Y sin que vosotros os enteréis.",
        ["Es el servicio ideal si ya lo habéis organizado todo y queréis llegar al gran día sin tener que estar pendientes de nada. También está incluido en nuestra organización integral.",
         "Nos ponemos al día de todo lo que habéis preparado, hablamos con cada proveedor y construimos con vosotros el guion del día."],
        [("Para quién", "Parejas que lo han organizado y quieren disfrutar"), ("Empezamos", "Con una reunión diez días antes de la boda"),
         ("Estamos", "De la ceremonia al baile"), ("Incluido en", "La organización integral")],
        "Reservar coordinación", "contacto.html?tipo=boda&amp;servicio=Coordinaci%C3%B3n%20del%20d%C3%ADa%20B")
    c += incluye("Qué incluye este servicio", [
        ("Reunión diez días antes", "Nos vemos con vosotros para repasarlo todo, resolver dudas y conocer cada detalle de lo que habéis preparado."),
        ("Un timing a vuestra medida", "Elaboramos juntos el guion del día: horarios, momentos, entradas, discursos y sorpresas."),
        ("Contacto con todos los proveedores", "Hablamos previamente con cada profesional implicado para que todos sepan qué, cómo y cuándo."),
        ("Supervisión en directo", "Coordinamos y supervisamos desde el momento de la ceremonia hasta el momento del baile."),
        ("Imprevistos resueltos", "Si surge cualquier problema, lo solucionamos sin que altere el curso de la boda."),
        ("Plan B preparado", "Si el tiempo cambia, el plan alternativo está listo para activarse sin perder la magia."),
    ], foto=('eire-baile', 'Novios bailando en su boda'))
    c += """
<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <h2 class="titulo t-l">Un día B, de principio a fin</h2>
    <p class="suave" style="margin-top:1rem;max-width:52ch">Así acompañamos cada momento. El vuestro puede tener otro orden: lo diseñamos con vosotros.</p>
    <ol class="pasos revelar" style="--n:5">
      <li style="--i:0"><span class="paso-n" aria-hidden="true">1</span><h3>Antes de la ceremonia</h3><p>Revisamos montajes, recibimos a los proveedores y confirmamos horarios.</p></li>
      <li style="--i:1"><span class="paso-n" aria-hidden="true">2</span><h3>La ceremonia</h3><p>Entradas, música, lecturas y anillos, en su momento exacto.</p></li>
      <li style="--i:2"><span class="paso-n" aria-hidden="true">3</span><h3>El cóctel</h3><p>Coordinamos el servicio, las fotos y el paso de los invitados al banquete.</p></li>
      <li style="--i:3"><span class="paso-n" aria-hidden="true">4</span><h3>El banquete</h3><p>Tiempos de cocina, discursos, regalos y sorpresas, sin esperas.</p></li>
      <li style="--i:4"><span class="paso-n" aria-hidden="true">5</span><h3>El baile</h3><p>El primer baile, la música y la fiesta. Y vosotros, a disfrutar.</p></li>
    </ol>
  </div>
</section>"""
    c += fotos("trio", [("eire-silueta", "Silueta de los novios en la puerta"), ("eire-baile", "Primer baile de los novios"), ("eire-noche", "Beso de los novios de noche")])
    c += cita("Que ese día solo os dediquéis a disfrutar junto a vuestra familia y amigos.", "Laura Leal, Eire Eventos", musgo=True)
    c += faq([
        ("Lo hemos organizado nosotros. ¿Podéis coordinar solo el día?", "Sí, para eso existe este servicio. Nos ponemos al día de todo y nos encargamos de que salga como lo habéis soñado."),
        ("¿Cuándo empezáis a trabajar con nosotros?", "Tenemos una reunión con vosotros diez días antes de la boda y, antes del día, hablamos con todos los proveedores implicados."),
        ("¿Hasta qué momento estáis en la boda?", "Coordinamos y supervisamos desde la ceremonia hasta el momento del baile."),
        ("¿Y si algo sale mal?", "Para eso estamos. Resolvemos los imprevistos sin que altere el curso de la boda y, casi siempre, sin que lo notéis."),
    ])
    c += relacionados(["eire-organizacion", "eire-diseno-decoracion", "eire-extras"])
    c += llamada("Disfrutad de vuestro día", "Contadnos la fecha y lo que tenéis preparado. Nosotras nos ocupamos del resto.", "boda", "Coordinación del día B")
    return documento("Coordinación del día de la boda | Eire Eventos", "Coordinación del día B: timing, proveedores y supervisión de la ceremonia al baile.", c, "eire", True, "eire")


def destino():
    c = heroe("eire-highlands", "Novios en las Highlands escocesas", MIGA_E + [("Bodas en Galicia y Escocia", "")],
              "Bodas en Galicia y Escocia", "Eire significa raíces celtas: Galicia, Irlanda, Escocia y el norte de Europa. Lugares donde está un pedacito de mi corazón.")
    c += intro(
        "Encontramos la inspiración en lo que nos rodea: la naturaleza, el entorno, los viajes y las raíces gallegas. Sus paisajes de vegetación imponente, sus colores y sus costumbres. Por eso también organizamos bodas en los países celtas.",
        ["En Galicia trabajamos en pazos, fincas y monasterios con espacios preparados para que el tiempo nunca sea un impedimento. En Escocia contamos con proveedores maravillosos y con localizaciones increíbles: castillos escoceses y lugares con un encanto especial en ciudades como Edimburgo.",
         "Y si soñáis con otro lugar del mundo, también. Con delegaciones en Barcelona, Madrid y Edimburgo, llevamos el estilo Eire allí donde queráis casaros."],
        [("Galicia", "Pazos, fincas, monasterios y costa"), ("Escocia", "Castillos, Highlands y Edimburgo"),
         ("También", "Barcelona, Madrid y cualquier lugar del mundo"), ("Idiomas", "Español e inglés")],
        "Hablar de nuestra boda de destino", "contacto.html?tipo=boda&amp;servicio=Boda%20de%20destino%20en%20Escocia%20o%20Galicia")
    c += """
<section class="eire-apertura" style="min-height:80vh">
  <div class="foto"><img src="img/lugar-pazo.jpg" alt="Estanque y puente de piedra en el Pazo de Oca" loading="lazy"></div>
  <div class="texto">
    <h2 class="titulo t-l" style="margin-bottom:1.4rem">Galicia</h2>
    <p>El lugar que más me inspira. Su entorno, sus rincones, su gente y sus antepasados celtas. Aquí nos encantan las bodas en contacto con la naturaleza, al aire libre, en pazos centenarios y fincas rodeadas de bosque.</p>
    <p>Hemos celebrado bodas en lugares como el Monasterio de Samos, el Pazo de Treilán, el Pazo de Sergude, el Pazo de San Lorenzo o el Palacio del Carmen en Santiago.</p>
    <p class="cita-propia">Por suerte, en las fincas y los pazos siempre tenemos espacios preparados.</p>
  </div>
</section>
<section class="eire-apertura" style="min-height:80vh">
  <div class="texto" style="background:#2c3528">
    <h2 class="titulo t-l" style="margin-bottom:1.4rem">Escocia</h2>
    <p>Castillos, valles infinitos, casas de piedra y la luz cambiante de las Highlands. Desde Eire Edinburgh organizamos bodas de destino en Escocia con proveedores locales de confianza.</p>
    <p>Edimburgo, Glencoe o un castillo como Dundas Castle: escenarios que parecen sacados de un cuento y que encajan con la esencia celta de Eire.</p>
    <p class="cita-propia">En Escocia tengo un pedacito de mi corazón.</p>
  </div>
  <div class="foto"><img src="img/eire-escocia-casa.jpg" alt="Novios frente a una casa blanca en un valle escocés" loading="lazy"></div>
</section>"""
    c += """
<section class="mas-aire">
  <div class="envoltorio">
    <h2 class="titulo t-l">Lugares que nos inspiran</h2>
    <div class="lugares">
      <article class="lugar-ficha"><figure><img src="img/lugar-pazo.jpg" alt="Pazo de Oca" loading="lazy"></figure><p class="zona">Galicia</p><h3>Pazos centenarios</h3><p>Jardines, piedra y estanques. Como el Pazo de Oca, uno de los más bellos de Galicia.</p></article>
      <article class="lugar-ficha"><figure><img src="img/lugar-cascada.jpg" alt="Cascada entre rocas cubiertas de musgo" loading="lazy"></figure><p class="zona">Galicia</p><h3>Naturaleza gallega</h3><p>Bosques, ríos y cascadas para sesiones y ceremonias con alma.</p></article>
      <article class="lugar-ficha"><figure><img src="img/lugar-invernadero.jpg" alt="Banquete bajo un invernadero de cristal con guirnaldas" loading="lazy"></figure><p class="zona">Galicia</p><h3>Fincas con plan B</h3><p>Invernaderos y espacios cubiertos para celebrar al aire libre sin miedo al tiempo.</p></article>
      <article class="lugar-ficha"><figure><img src="img/lugar-edimburgo.jpg" alt="Vista de Edimburgo desde Calton Hill" loading="lazy"></figure><p class="zona">Escocia</p><h3>Edimburgo</h3><p>Una ciudad con un encanto especial, perfecta para bodas urbanas e íntimas.</p></article>
      <article class="lugar-ficha"><figure><img src="img/eire-highlands.jpg" alt="Novios en las Highlands" loading="lazy"></figure><p class="zona">Escocia</p><h3>Highlands</h3><p>Paisajes salvajes y románticos para ceremonias y sesiones inolvidables.</p></article>
      <article class="lugar-ficha"><figure><img src="img/eire-nueva-york.jpg" alt="Postboda en Nueva York" loading="lazy"></figure><p class="zona">El mundo</p><h3>Postbodas en cualquier lugar</h3><p>Como la postboda de G&amp;S en Nueva York. Si lo soñáis, lo organizamos.</p></article>
    </div>
  </div>
</section>"""
    c += pasos("Cómo organizamos una boda de destino", [
        ("Primera conversación", "Por videollamada o en persona, nos contáis dónde y cómo la soñáis."),
        ("Propuesta de lugares", "Os enviamos una selección de espacios y proveedores locales."),
        ("Visitas", "Os acompañamos a conocerlos, en persona o en directo por vídeo."),
        ("Viaje y boda", "Coordinamos la logística del día y lo vivimos con vosotros allí."),
    ], seccion_extra=" sin-arriba")
    c += cita("Sus paisajes con esa vegetación tan imponente, sus colores, sus costumbres. Por esta razón también organizamos bodas en estos países.", "Laura Leal, Eire Eventos", musgo=True)
    c += faq([
        ("¿Tenemos que viajar antes de la boda?", "No siempre es imprescindible. Muchas visitas y reuniones se pueden hacer por videollamada, y os acompañamos en las que queráis hacer en persona."),
        ("¿Trabajáis con proveedores locales en Escocia?", "Sí. Desde Eire Edinburgh contamos con proveedores escoceses de confianza para cada parte de la boda."),
        ("¿Podemos casarnos en Galicia viviendo fuera?", "Claro. Nos encargamos de todo desde aquí y os mantenemos al día en cada paso."),
        ("¿Organizáis también la postboda?", "Sí. Una postboda en otro país es una forma preciosa de alargar la historia, como hicieron G&amp;S en Nueva York."),
    ])
    c += relacionados(["eire-organizacion", "eire-coordinacion", "eire-bodas-reales"])
    c += llamada("¿Dónde queréis casaros?", "Galicia, Escocia o cualquier lugar del mundo. Contadnos y empezamos a buscarlo.", "boda", "Boda de destino en Escocia o Galicia", foto="eire-escocia-casa")
    return documento("Bodas de destino en Galicia y Escocia | Eire Eventos", "Bodas en pazos gallegos, castillos escoceses, Edimburgo y destino. Wedding planner Eire Eventos y Eire Edinburgh.", c, "eire", True, "eire")


def empresa():
    c = heroe("empresa-invernadero", "Evento con invitados en un invernadero con lámpara de araña", MIGA_E + [("Eventos de empresa", "")],
              "Eventos de empresa", "Un evento bien pensado habla más de una marca que cien publicaciones apresuradas.")
    c += intro(
        "Organizamos eventos empresariales como presentaciones de nuevos productos, lanzamientos de marcas o presentaciones de nuevas colecciones. Nos encargamos de la organización, el diseño y la coordinación de manera especial y profesional.",
        ["Llevamos a los eventos de empresa la misma delicadeza que a una boda: un concepto claro, una estética cuidada y una coordinación que no deja nada al azar.",
         "Desde nuestras delegaciones en Galicia, Barcelona, Madrid y Edimburgo organizamos también congresos, jornadas y encuentros profesionales."],
        [("Para quién", "Marcas, empresas y asociaciones"), ("Formatos", "Presentaciones, desfiles, cierres de año y jornadas"),
         ("Dónde", "Galicia, Barcelona, Madrid y Edimburgo"), ("Con estrategia", "Si lo necesitas, de la mano de Estudio Vérida")],
        "Organizar un evento", "contacto.html?tipo=empresa")
    c += incluye("Qué eventos organizamos", [
        ("Presentaciones de producto", "El escenario adecuado para que tu producto se entienda, se sienta y se recuerde."),
        ("Lanzamientos de marca", "El primer contacto de tu marca con su público, cuidado al detalle."),
        ("Desfiles y colecciones", "Pasarelas, photocalls y presentaciones de nuevas colecciones de moda y novia."),
        ("Cierres de año", "Un punto final elegante para tu equipo y tus clientes, que refuerza por qué confían en ti."),
        ("Jornadas y congresos", "Encuentros profesionales con ponentes, talleres y experiencias para los asistentes."),
        ("Networking y masterclass", "Formatos íntimos para crear relaciones reales entre empresarios y profesionales."),
    ], foto=('empresa-photocall', 'Photocall de un evento de empresa'))
    c += """
<section class="mas-aire" style="background:var(--niebla-2)">
  <div class="envoltorio intro-grid">
    <div class="cuerpo">
      <h2 class="titulo t-l">Un ejemplo: las Jornadas Eire</h2>
      <p class="entradilla" style="margin-top:1.4rem">Un evento en el que reunimos a un selecto grupo de proveedores del sector de las bodas. Un encuentro más íntimo y personal que una feria convencional.</p>
      <p>Las parejas podían conocer personalmente a los profesionales, asistir a charlas, recibir tratamientos de belleza e incluso conocer a los diseñadores de su vestido. Participaron proveedores de fotografía, moda nupcial, música en directo, belleza, peluquería, floristería, catering, bodegas, mesas dulces, joyería e invitaciones.</p>
      <p>Lo celebramos el 6 de mayo de 2018 en el Pazo El Castriño, en Vilagarcía de Arousa, con sus jardines y su catering, y con Zankyou como colaborador.</p>
    </div>
    <figure><img src="img/lugar-castrino.jpg" alt="Jardines del Pazo El Castriño" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover"><img src="img/jornadas-detalle.jpg" alt="Detalle de un expositor en las Jornadas Eire" loading="lazy" style="width:60%;margin-top:14px;margin-left:auto"></figure>
  </div>
</section>"""
    c += """
<section class="mas-aire">
  <div class="envoltorio">
    <div class="empresa-fotos" style="grid-template-columns:repeat(3,1fr)">
      <img class="alta" src="img/empresa-mesa.jpg" alt="Mesa larga preparada para una cena de empresa" loading="lazy">
      <img class="alta" src="img/empresa-noche.jpg" alt="Invitados en un evento de noche" loading="lazy">
      <img class="alta" src="img/eire-pasarela.jpg" alt="Photocall con alas de plumas en una presentación" loading="lazy">
      <img class="ancha" style="grid-column:1/3" src="img/empresa-photocall.jpg" alt="Photocall en un evento de moda nupcial" loading="lazy">
      <img class="alta" src="img/empresa-mercado.jpg" alt="Puesto de frutas y flores en un evento" loading="lazy">
    </div>
  </div>
</section>"""
    c += pasos("Cómo trabajamos un evento de empresa", [
        ("Briefing", "Qué quieres conseguir, para quién y con qué presupuesto."),
        ("Concepto", "La idea, el espacio y la experiencia que vivirán los asistentes."),
        ("Producción", "Proveedores, montaje, invitaciones, logística y guion."),
        ("El evento", "Coordinación en directo para que tú solo atiendas a tus invitados."),
    ], seccion_extra=" sin-arriba")
    c += faq([
        ("¿Cuál es la diferencia con los eventos boutique de Estudio Vérida?", "Si lo que necesitas es que organicemos tu evento, es Eire. Si además quieres que el evento forme parte de una estrategia para posicionar tu marca, lo trabajamos desde Estudio Vérida."),
        ("¿Solo trabajáis en Galicia?", "No. Organizamos eventos en Galicia, Barcelona, Madrid y Edimburgo, y nos desplazamos a donde haga falta."),
        ("¿Os encargáis del espacio y los proveedores?", "Sí. Buscamos el espacio, seleccionamos a los proveedores y coordinamos todo el montaje."),
    ])
    c += relacionados(["verida-eventos-boutique", "eire-diseno-decoracion", "eire-bodas-destino"])
    c += llamada("¿Qué evento tienes en mente?", "Cuéntanos la fecha, el tipo de evento y cuántas personas esperas.", "empresa", foto="empresa-noche")
    return documento("Eventos de empresa | Eire Eventos", "Presentaciones de producto, lanzamientos, desfiles, cierres de año y jornadas en Galicia, Barcelona, Madrid y Edimburgo.", c, "eire", True, "eire")


def extras():
    c = heroe("extra-preparativos", "Novia preparándose junto a una ventana", MIGA_E + [("Extras y momentos previos", "")],
              "Extras y momentos previos", "Antes del gran día también hay momentos que merecen cuidarse.")
    c += intro(
        "Como servicios extras os ofrecemos despedidas de soltera diferentes, meriendas de amigas en lugares exclusivos, beauty parties y viajes de amigos. Y os acompañamos en uno de los momentos más emocionantes: la búsqueda del vestido.",
        ["Son experiencias pensadas con el mismo cuidado que una boda: un lugar especial, un plan a vuestra medida y todos los detalles resueltos.",
         "También os acompañamos y asesoramos en la elección del vestido de novia, con visitas a ateliers y diseñadores."],
        [("Para quién", "Novias, parejas y grupos de amigos"), ("Qué incluye", "Despedidas, beauty party, viajes y asesoramiento"),
         ("Se puede", "Combinar con la organización de la boda"), ("Con", "Ateliers y salones de belleza de confianza")],
        "Organizar un extra", "contacto.html?tipo=boda&amp;servicio=Extras%3A%20despedidas%2C%20beauty%20party%2C%20vestido")
    c += incluye("Qué podemos organizar", [
        ("Despedidas diferentes", "Lejos de lo típico: planes con encanto, lugares exclusivos y experiencias para recordar."),
        ("Meriendas de amigas", "Una tarde especial en un lugar único, con todos los detalles preparados."),
        ("Beauty party", "Una sesión de belleza con tus amigas, como las que hemos organizado con el Salón de Belleza Ana Mancebo."),
        ("Viajes de amigos", "Escapadas organizadas para celebrar antes del gran día."),
        ("Asesoramiento del vestido", "Te acompañamos y aconsejamos en la elección del vestido de novia."),
        ("Visitas a ateliers", "Concertamos y te acompañamos a ateliers y diseñadores, para conocer de cerca a quien creará tu vestido."),
    ], foto=('extra-vestido', 'Vestido de novia'))
    c += fotos("trio", [("extra-tocado", "Tocado dorado sobre una caja"), ("extra-zapatos", "Zapatos de novia en tono rosa"), ("extra-ramo", "Ramo de novia blanco")])
    c += fotos("duo", [("extra-amigas", "Amigas abrazándose en una celebración"), ("extra-belleza", "Perfumes y productos de belleza")])
    c += cita("Nos mueve sentirnos realizadas, poder identificar nuestro sello en cada evento y aportar nuestro granito de arena a cada pequeño detalle.", "Laura Leal, Eire Eventos", musgo=True)
    c += faq([
        ("¿Puedo contratar un extra sin contratar la boda?", "Sí. Escríbenos y te contamos cómo lo organizaríamos."),
        ("¿Dónde organizáis las despedidas?", "Donde queráis. Os proponemos lugares exclusivos en Galicia, Barcelona, Madrid o fuera de España."),
        ("¿Cómo funciona el asesoramiento del vestido?", "Hablamos contigo sobre tu estilo y tu boda, te recomendamos ateliers y diseñadores y te acompañamos en las visitas."),
    ])
    c += relacionados(["eire-organizacion", "eire-diseno-decoracion", "eire-bodas-reales"])
    c += llamada("¿Celebramos antes del gran día?", "Cuéntanos qué plan tienes en mente y para cuántas personas.", "boda", "Extras: despedidas, beauty party, vestido", foto="extra-preparativos")
    return documento("Despedidas, beauty party y asesoramiento de vestido | Eire Eventos", "Despedidas diferentes, beauty parties, viajes de amigos y asesoramiento del vestido de novia.", c, "eire", True, "eire")


def bodas_reales():
    c = heroe("eire-claustro", "Novios en un claustro de piedra", MIGA_E + [("Bodas reales y editoriales", "")],
              "Bodas reales", "Personas que confiaron en nuestro trabajo y en nuestros consejos. Momentos que siguen en nuestro corazón.")
    c += f"""
<section class="mas-aire">
  <div class="envoltorio">
    <h2 class="titulo t-l">Historias que guardamos</h2>
    {HISTORIAS}
  </div>
</section>
<section class="mas-aire sin-arriba" aria-labelledby="galeria-titulo">
  <div class="envoltorio">
    <div class="cabeza-seccion"><h2 class="titulo t-l" id="galeria-titulo">Galería</h2><p class="suave">Filtra por tipo de foto y toca cualquiera para verla grande.</p></div>
    {galeria(GALERIA_COMPLETA, FILTROS)}
  </div>
</section>
<section class="mas-aire" style="background:var(--niebla-2)">
  <div class="envoltorio intro-grid">
    <div class="cuerpo">
      <h2 class="titulo t-xl">Inefable</h2>
      <p class="entradilla" style="margin-top:1.2rem">Que no puede ser expresado con palabras. Un amor tan especial que no se puede explicar. Esta editorial no podía llamarse de otra manera.</p>
      <p>Son sensaciones, recuerdos, sentimientos. Una búsqueda de los orígenes, una influencia gallega, irlandesa y escocesa. Esa influencia celta de una manera elegante y sutil.</p>
      <p>Esa sensación de saber que estás en el lugar perfecto, que te hace sentir especial y encontrarte a ti misma. Y cuando encuentras a esa persona, te das cuenta de que no necesitas a nadie más.</p>
      <p>Una sesión que implicaba más que simplemente trabajo, en la que todo el equipo captó la idea a la perfección e incluso la mejoró con su magia personal.</p>
    </div>
    <figure><img src="img/editorial-tiara.jpg" alt="Pareja de la editorial Inefable" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover"><img src="img/editorial-sergude.jpg" alt="Pareja abrazada en la editorial Inefable" loading="lazy" style="width:70%;margin:14px 0 0 auto"></figure>
  </div>
  <div class="envoltorio" style="margin-top:3rem">
    <h3 class="titulo t-m">Equipo de la editorial</h3>
    <ul class="creditos">
      <li><span>Diseño y organización</span>Eire Eventos</li>
      <li><span>Localización</span>Pazo de Sergude</li>
      <li><span>Fotografía</span>Manu Díaz Fotografía</li>
      <li><span>Vestidos de novia</span>Tul Novias</li>
      <li><span>Diseñador</span>José María Peiró</li>
      <li><span>Tocados</span>Martina Dorta</li>
      <li><span>Peluquería</span>Forján Peluqueros</li>
      <li><span>Maquillaje</span>Salón de Belleza Ana Mancebo</li>
      <li><span>Zapatos</span>Doriani</li>
      <li><span>Traje de novio</span>Félix Ramiro Coruña</li>
      <li><span>Floristería</span>Te prometo un jardín de rosas</li>
      <li><span>Mobiliario</span>Taller&amp;co</li>
      <li><span>Mesa dulce</span>Las delicias de Teresa</li>
      <li><span>Vajilla</span>Witchneeds</li>
      <li><span>Gráfica</span>Doblele Studio</li>
      <li><span>Modelos</span>New Models Galicia</li>
    </ul>
  </div>
</section>
{TESTIMONIOS}
"""
    c += relacionados(["eire-organizacion", "eire-diseno-decoracion", "eire-bodas-destino"], "¿Queréis una boda así?")
    c += llamada("Vuestra historia puede ser la siguiente", "Contadnos cómo os imagináis ese día.", "boda", foto="eire-noche")
    return documento("Bodas reales y editoriales | Eire Eventos", "Historias de bodas reales, galería y la editorial Inefable en el Pazo de Sergude.", c, "eire", True, "eire", galeria=True)


PAGINAS = {
    "eire": eire_inicio,
    "eire-diseno-decoracion": diseno,
    "eire-organizacion": organizacion,
    "eire-coordinacion": coordinacion,
    "eire-bodas-destino": destino,
    "eire-eventos-empresa": empresa,
    "eire-extras": extras,
    "eire-bodas-reales": bodas_reales,
}
