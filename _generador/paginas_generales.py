# -*- coding: utf-8 -*-
"""Portada, Sobre Laura y Contacto."""
from plantilla import *


def portada():
    tiles_e = [("esc-a", SERV_EIRE[1]), ("esc-b", SERV_EIRE[0]), ("esc-c", SERV_EIRE[2]), ("esc-d", SERV_EIRE[3]), ("esc-e", SERV_EIRE[4]),
               ("esc-f", SERV_EIRE[5]), ("esc-g", TODOS["eire-bodas-reales"])]
    te = "".join(f'<a class="{c}" href="{s}.html"><img src="img/{i}.jpg" alt="" loading="lazy"><div class="pieza"><h3>{n}</h3><p>{f}</p></div></a>' for c, (s, n, f, i) in tiles_e)
    tiles_v = [("esc-f", SERV_VERIDA[0]), ("esc-g", SERV_VERIDA[1]), ("esc-f", SERV_VERIDA[2]), ("esc-g", SERV_VERIDA[3])]
    tv = "".join(f'<a class="{c} esc-verida" href="{s}.html"><img src="img/{i}.jpg" alt="" loading="lazy"><div class="pieza"><h3>{n}</h3><p>{f}</p></div></a>' for c, (s, n, f, i) in tiles_v)
    cuerpo = f"""
<section class="portada" aria-label="Elige casa">
  <a class="casa casa-eire" href="eire.html">
    <img class="fondo" src="img/eire-hero.jpg" alt="Pareja de novios caminando por las Highlands escocesas">
    <img class="logo" src="img/logo-eire-monograma.png" alt="">
    <h1 class="nombre">Eire<br>Eventos</h1>
    <p class="que">Bodas y eventos de lujo, cuidados hasta el último detalle.</p>
    <p class="donde">Galicia, Barcelona y Escocia</p>
    <span class="entrar">Entrar en Eire Eventos</span>
  </a>
  <a class="casa casa-verida" href="verida.html">
    <img class="fondo" src="img/verida-hero.jpg" alt="Laura Leal, fundadora de Estudio Vérida">
    <img class="logo" src="img/logo-verida-blanco.png" alt="">
    <p class="nombre">Estudio<br>Vérida</p>
    <p class="que">Estrategia y dirección creativa para negocios que quieren dar el siguiente paso.</p>
    <p class="donde">Presencial y online</p>
    <span class="entrar">Entrar en Estudio Vérida</span>
  </a>
  <span class="costura" aria-hidden="true"></span>
</section>

<section class="puente mas-aire">
  <div class="envoltorio puente-grid">
    <img class="retrato" src="img/verida-laura-sonrisa.jpg" alt="Laura Leal sonriendo, retrato en blanco y negro" loading="lazy">
    <div>
      <h2 class="titulo t-l">Soy Laura. Llevo años creando experiencias, y hoy lo hago desde dos casas.</h2>
      <p class="entradilla">Eire nació de mi pasión por las bodas y los eventos. Vérida nace de todo lo que aprendí por el camino: que una marca, como un evento, funciona cuando cada detalle tiene sentido.</p>
      <p class="entradilla">Las dos comparten equipo, criterio y forma de trabajar. Cambia lo que vienes a crear.</p>
      <div class="eleccion">
        <a href="eire.html" class="eleccion-eire"><span class="velo" aria-hidden="true"><img src="img/eire-escocia-abrazo.jpg" alt="" loading="lazy"></span><span class="sello"><img src="img/logo-eire-monograma.png" alt=""></span><span class="texto"><strong>Te casas o celebras algo importante</strong><span class="bajada">Eire Eventos organiza tu boda o el evento de tu empresa.</span></span><span class="ir" aria-hidden="true"></span></a>
        <a href="verida.html" class="eleccion-verida"><span class="velo" aria-hidden="true"><img src="img/verida-laura-camisa.jpg" alt="" loading="lazy"></span><span class="sello"><img src="img/logo-verida-blanco.png" alt=""></span><span class="texto"><strong>Tu negocio necesita dirección</strong><span class="bajada">Estudio Vérida trabaja tu estrategia, tu marca y cómo vendes.</span></span><span class="ir" aria-hidden="true"></span></a>
      </div>
    </div>
  </div>
</section>

<section class="mas-aire sin-arriba" aria-labelledby="t-eire">
  <div class="envoltorio">
    <div class="cabeza-seccion"><div><h2 class="titulo t-l" id="t-eire">Eire Eventos</h2><p class="suave" style="margin-top:.6rem">Bodas y eventos que se sienten. Toca un servicio para conocerlo a fondo.</p></div><a class="enlace-flecha" href="eire.html">Todo Eire Eventos</a></div>
    <div class="escaparate">{te}</div>
  </div>
</section>

<section class="mas-aire" style="background:#000;color:var(--hueso)" data-oscuro aria-labelledby="t-verida">
  <div class="envoltorio">
    <div class="cabeza-seccion"><div><h2 class="titulo t-l" id="t-verida" style="color:#fff">Estudio Vérida</h2><p style="margin-top:.6rem;color:var(--plata)">Estrategia, dirección creativa y experiencias para negocios en crecimiento.</p></div><a class="enlace-flecha" href="verida.html">Todo Estudio Vérida</a></div>
    <div class="escaparate">{tv}</div>
  </div>
</section>

<section class="laura mas-aire">
  <div class="envoltorio laura-grid">
    <img src="img/laura-galicia.jpg" alt="Laura Leal entre la vegetación de Galicia" loading="lazy">
    <div>
      <h2 class="titulo t-l">Catalana, afincada en Galicia y con el corazón en Escocia</h2>
      <p>Tres lugares que son mis raíces, mi presente y mi inspiración. Tengo la mente estratégica de una empresaria y el alma sensible de una creadora.</p>
      <p>Mi trayectoria está unida por tres pasiones: la moda, la decoración y la organización de eventos. Tres formas de entender la belleza, el detalle y la experiencia.</p>
      <div class="tres"><div><strong>Moda</strong><span>el gusto por el detalle</span></div><div><strong>Decoración</strong><span>la belleza de los espacios</span></div><div><strong>Eventos</strong><span>la experiencia completa</span></div></div>
      <p style="margin-top:2rem"><a class="btn" href="sobre-laura.html">Conocer a Laura</a></p>
    </div>
  </div>
</section>

<section class="voces mas-aire">
  <div class="envoltorio">
    <figure class="voces-grid revelar" style="grid-template-columns:1fr;margin-top:0;max-width:52rem">
      <blockquote style="font-size:clamp(1.6rem,3vw,2.6rem);line-height:1.25">«El trabajar con Laura ha sido fantástico. Su organización, su pasión por lo que hace, y ella misma transmite su pasión por todo lo que hace.»</blockquote>
      <figcaption>Ana Mancebo</figcaption>
    </figure>
  </div>
</section>
{llamada("¿Qué quieres crear?", "Una boda, un evento o el siguiente paso de tu negocio. Cuéntanoslo y te respondemos personalmente.", "boda", foto="eire-luces")}
"""
    return documento("Laura Leal | Eire Eventos y Estudio Vérida",
                     "Dos casas, una misma mirada. Eire Eventos: bodas y eventos de lujo en Galicia, Barcelona y Escocia. Estudio Vérida: estrategia y dirección creativa para tu negocio.",
                     cuerpo, "eire", True, "")


def sobre_laura():
    c = heroe("verida-laura-bolso", "Laura Leal caminando con su portátil", [("Inicio", "index.html"), ("Sobre Laura", "")],
              "Laura Leal", "Wedding planner, empresaria y directora creativa. Fundadora de Eire Eventos y Estudio Vérida.", corto=True)
    c += """
<section class="laura mas-aire">
  <div class="envoltorio laura-grid">
    <img src="img/laura-galicia.jpg" alt="Laura Leal entre la vegetación de Galicia" loading="lazy">
    <div>
      <h2 class="titulo t-l">¿Nos conocemos un poco mejor?</h2>
      <p>Mi nombre es Laura. Soy catalana, afincada en Galicia y con el corazón en Escocia. Tres lugares que representan mis raíces, mi presente y mi inspiración constante. De cada uno he aprendido algo distinto: la fuerza del origen, la calma del ahora y la magia de los paisajes que despiertan la creatividad.</p>
      <p>Apasionada de mi familia y de mis valores, todo lo que creo gira en torno a ellos. Son mi motor, mi equilibrio y la razón por la que busco siempre crear desde la autenticidad.</p>
      <p>Me considero multidisciplinar e indivisible: con la mente estratégica de una empresaria y el alma sensible de una creadora. Comercial y de ventas por vocación, empresaria desde que tengo uso de razón.</p>
    </div>
  </div>
</section>

<section class="mas-aire">
  <div class="envoltorio intro-grid">
    <div class="cuerpo">
      <h2 class="titulo t-l">Por qué Eire</h2>
      <p class="entradilla" style="margin-top:1.4rem">Me suelen preguntar por qué Eire. Es muy difícil de expresar: es una sensación, un sentimiento. Al escuchar Eire se me eriza la piel, porque es una pasión, un sueño. Soy yo.</p>
      <p>Mi vida profesional siempre estuvo ligada a la administración y al mundo comercial, aunque siempre hubo un pequeño vacío. En esa etapa de mi vida nace Eire, que es más que un sueño: es lo que me apasiona, lo que me hace feliz y lo que me hace crecer.</p>
      <p>Me formé en el Programa de dirección de empresas de Wedding Planner de Clouds Academy, con Cecilia Casals: marketing, branding, contrataciones y prácticas en bodas reales. Ahí se fusionaron mis años como administradora y comercial con la parte creativa.</p>
    </div>
    <figure><img src="img/lugar-edimburgo.jpg" alt="Vista de Edimburgo" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover"></figure>
  </div>
</section>

<section class="mas-aire" style="background:#000;color:var(--hueso)" data-oscuro>
  <div class="envoltorio intro-grid">
    <figure><img src="img/verida-laura-sentada.jpg" alt="Laura Leal pensativa, en blanco y negro" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover;filter:grayscale(1)"></figure>
    <div class="cuerpo">
      <h2 class="titulo t-l" style="color:#fff">Y por qué Vérida</h2>
      <p class="entradilla" style="margin-top:1.4rem;color:#d9d6d0">De mi recorrido, de las personas y profesionales que me han acompañado, y de una necesidad profunda de seguir creciendo, nace Studio Vérida: un espacio donde la comunicación se vive desde la sensibilidad, la estrategia y la verdad.</p>
      <p style="color:var(--plata)">Creo que las marcas más poderosas no se fuerzan: se revelan. Y cuando lo hacen, todo cobra sentido: la estética, la emoción y la dirección.</p>
      <p style="color:var(--plata)">Hoy acompaño a marcas y personas que quieren construir desde su esencia. Ayudo a transformar ideas en universos visuales y emocionales, donde cada detalle comunica quiénes somos y qué queremos dejar en el mundo.</p>
      <p style="margin-top:2rem"><a class="btn" style="background:#fff;color:#000;border-color:#fff" href="verida.html">Conocer Estudio Vérida</a></p>
    </div>
  </div>
</section>

<section class="mas-aire">
  <div class="envoltorio estrecho">
    <h2 class="titulo t-l">Mi camino</h2>
    <ol class="linea-tiempo revelar">
      <li><span class="anio">2017</span><div><h3>Nace Eire Eventos</h3><p>Después de formarme en Clouds Academy, fundo Eire Eventos junto a un equipo de profesionales para organizar bodas que emocionen en cada momento.</p></div></li>
      <li><span class="anio">2017</span><div><h3>Editorial Inefable</h3><p>Una sesión en el Pazo de Sergude con influencia celta, elegante y sutil, junto a un equipo de colaboradores increíble.</p></div></li>
      <li><span class="anio">2018</span><div><h3>Jornadas Eire</h3><p>Reunimos a un selecto grupo de proveedores en el Pazo El Castriño, en un encuentro más íntimo que una feria de bodas.</p></div></li>
      <li><span class="anio">2019</span><div><h3>Talleres y masterclass</h3><p>Empiezo a compartir lo aprendido con talleres y masterclass para el sector.</p></div></li>
      <li><span class="anio">2020</span><div><h3>Eire en la prensa</h3><p>Nuestras bodas aparecen en ¡Hola! Novias y en blogs de bodas nacionales.</p></div></li>
      <li><span class="anio">2022</span><div><h3>Barcelona, Madrid y Edimburgo</h3><p>Eire crece con delegaciones en Barcelona, Madrid y Edimburgo, y con bodas de destino en Escocia.</p></div></li>
      <li class="es-verida"><span class="anio">2025</span><div><h3>Nace Studio Vérida</h3><p>Una casa de comunicación y dirección creativa para marcas que quieren construir desde su esencia.</p></div></li>
      <li class="es-verida"><span class="anio">2026</span><div><h3>Vérida crece</h3><p>Mentorías y cursos, un nuevo departamento de gestión y apoyo operativo, y una nueva oficina en Edimburgo.</p></div></li>
    </ol>
  </div>
</section>

<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <h2 class="titulo t-l">Lo que me mueve</h2>
    <div class="valores revelar">
      <div><strong>Familia y valores</strong><span>Son mi motor y mi equilibrio. Están detrás de todo lo que hago.</span></div>
      <div><strong>Autenticidad</strong><span>Crear desde la verdad, sin discursos prestados.</span></div>
      <div><strong>El detalle</strong><span>Soy muy organizada: siempre me acompañan mi agenda y mi bloc de notas.</span></div>
      <div><strong>Responsabilidad</strong><span>Una cualidad que me acompaña desde muy pequeñita.</span></div>
    </div>
  </div>
</section>

<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <h2 class="titulo t-l">Un equipo, no una persona sola</h2>
    <p class="suave" style="margin-top:1rem;max-width:56ch">Para mí y mi equipo el trabajo no es una mera profesión. Nos mueve sentirnos realizadas, poder identificar nuestro sello en cada evento y saber que vosotros estáis disfrutando de vuestro día, sin preocupaciones.</p>
    <div class="trio" style="margin-top:2.4rem">
      <img src="img/laura-equipo-evento.jpg" alt="Laura con una compañera en un evento" loading="lazy">
      <img src="img/empresa-equipo.jpg" alt="Equipo y colaboradores en un evento" loading="lazy">
      <img src="img/laura-evento-2.jpg" alt="Laura con una compañera en una jornada profesional" loading="lazy">
    </div>
  </div>
</section>
"""
    c += cita("El único modo de hacer un gran trabajo es amar lo que haces. Y mi pasión se llama Eire.", "Laura Leal", musgo=True)
    c += """
<section class="mas-aire">
  <div class="envoltorio">
    <h2 class="titulo t-m">¿Y ahora, nos conocemos?</h2>
    <div class="relacionados revelar">
      <a href="eire.html" style="--i:0"><figure><img src="img/eire-escocia-abrazo.jpg" alt="" loading="lazy"></figure><span class="rel-texto"><h3>Eire Eventos</h3><p>Bodas y eventos de lujo en Galicia, Barcelona y Escocia.</p><span class="rel-ver">Conocer Eire</span></span></a>
      <a href="verida.html" style="--i:1"><figure><img src="img/verida-laura-camisa.jpg" alt="" loading="lazy" style="filter:grayscale(1)"></figure><span class="rel-texto"><h3>Estudio Vérida</h3><p>Estrategia y dirección creativa para negocios en crecimiento.</p><span class="rel-ver">Conocer Vérida</span></span></a>
      <a href="contacto.html" style="--i:2"><figure><img src="img/verida-cafe.jpg" alt="" loading="lazy"></figure><span class="rel-texto"><h3>Hablemos</h3><p>Escríbeme por WhatsApp o por email y lo vemos con calma.</p><span class="rel-ver">Escribir a Laura</span></span></a>
    </div>
  </div>
</section>"""
    return documento("Sobre Laura Leal | Eire Eventos y Estudio Vérida", "Laura Leal: wedding planner, empresaria y directora creativa. Su historia, su camino y lo que la mueve.", c, "eire", True, "laura")


def contacto():
    c = f"""
<section class="mas-aire" style="padding-top:clamp(8rem,14vw,10rem)">
  <div class="envoltorio contacto-grid">
    <div>
      <h1 class="titulo t-xxl">Hablemos</h1>
      <p class="entradilla" style="margin-top:1.4rem">Cuéntanos qué quieres crear y te respondemos personalmente. Puedes escribirnos por WhatsApp, por email o con este formulario, que prepara el mensaje por ti.</p>
      <div class="datos">
        <a href="{WA}">WhatsApp +34 663 43 55 48</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      <div class="cuentas">
        <a href="https://www.instagram.com/eireeventos/" target="_blank" rel="noopener">@eireeventos<span>Bodas y eventos</span></a>
        <a href="https://www.instagram.com/studioverida/" target="_blank" rel="noopener">@studioverida<span>Estrategia de marca</span></a>
        <a href="https://www.instagram.com/eireedinburgh/" target="_blank" rel="noopener">@eireedinburgh<span>Bodas en Escocia</span></a>
        <a href="https://www.instagram.com/eire_barcelona/" target="_blank" rel="noopener">@eire_barcelona<span>Bodas en Barcelona</span></a>
      </div>
      <ul class="sedes sedes-oscuras" style="margin-top:2.4rem" aria-label="Dónde trabajamos"><li>Galicia</li><li>Barcelona</li><li>Madrid</li><li>Edimburgo</li><li>Online</li></ul>
    </div>

    <form class="formulario" id="formulario" novalidate>
      <fieldset>
        <legend>¿Qué quieres crear?</legend>
        <div class="opciones">
          <label><input type="radio" name="tipo" value="boda" checked><span>Una boda</span></label>
          <label><input type="radio" name="tipo" value="empresa"><span>Un evento de empresa</span></label>
          <label><input type="radio" name="tipo" value="marca"><span>Trabajar mi marca o negocio</span></label>
        </div>
      </fieldset>
      <div class="campo"><label for="servicio">¿Qué servicio te interesa?</label><select id="servicio" name="servicio"></select></div>
      <div class="dos-campos">
        <div class="campo"><label for="nombre">Tu nombre</label><input id="nombre" name="nombre" autocomplete="name" required></div>
        <div class="campo"><label for="detalle" id="detalle-label">Fecha y lugar aproximados</label><input id="detalle" name="detalle"></div>
      </div>
      <div class="campo"><label for="mensaje">Cuéntanos un poco más</label><textarea id="mensaje" name="mensaje"></textarea></div>
      <div class="enviar">
        <button class="btn" type="submit" id="btn-wa">Enviar por WhatsApp</button>
        <button class="btn btn-sec" type="button" id="btn-mail">Enviar por email</button>
      </div>
      <p class="aviso" id="aviso" role="status">Se abrirá WhatsApp o tu correo con el mensaje ya escrito.</p>
    </form>
  </div>
</section>
"""
    c += pasos("Qué pasa después", [
        ("Leemos tu mensaje", "Laura lo lee personalmente, no un sistema automático."),
        ("Te respondemos", "Te escribimos para conocer mejor tu idea y resolver dudas."),
        ("Primera reunión", "En persona o por videollamada, sin compromiso."),
        ("Propuesta", "Te enviamos una propuesta a tu medida."),
    ], seccion_extra=" sin-arriba")
    c += faq([
        ("¿Dónde trabajáis?", "Eire Eventos organiza bodas y eventos en Galicia, Barcelona, Madrid, Edimburgo y destino. Estudio Vérida trabaja de forma presencial y online."),
        ("No sé si necesito Eire o Vérida. ¿Qué hago?", "Escríbenos igualmente. Si te casas o celebras un evento, es Eire. Si quieres trabajar tu negocio o tu marca, es Vérida. Y si es un evento para posicionar tu marca, lo vemos juntos."),
        ("¿La primera reunión tiene coste?", "La primera conversación sirve para conocernos y entender qué necesitas. Escríbenos y te contamos cómo seguimos."),
    ])
    return documento("Contacto | Eire Eventos y Estudio Vérida", "Escríbenos por WhatsApp o email para organizar tu boda, tu evento de empresa o trabajar tu marca.", c, "eire", False, "contacto")


FRASES_EIRE = ["Vuestra boda,\nsin preocupaciones.", "De los pazos\na las Highlands.", "Cada detalle,\ncon alma."]
FRASES_VERIDA = ["¿Tu negocio\npide más?", "Que tu marca\nesté a tu altura.", "Estrategia\ncon alma."]


def portada_pendulo():
    """Variante de la portada: la costura entre las dos casas es el cordón de un medallón."""
    import html as h
    import json
    import re

    def frase(lista):
        spans = "".join(f"<span>{h.escape(l)}</span>" for l in lista[0].split("\n"))
        return f'<p class="frase" data-frases="{h.escape(json.dumps(lista, ensure_ascii=False))}">{spans}</p>'

    heroe_p = f"""
<section class="pendulo" id="pendulo" aria-label="Elige casa">
  <h1 class="oculto">Laura Leal: Eire Eventos y Estudio Vérida</h1>
  <div class="cara cara-eire">
    <img class="foto" src="img/eire-hero.jpg" alt="Pareja de novios caminando por las Highlands escocesas">
    <div class="contenido">
      <img class="sello-cara" src="img/logo-eire-monograma.png" alt="">
      <p class="casa-nombre">Eire Eventos</p>
      {frase(FRASES_EIRE)}
      <p class="bajada">Bodas y eventos de lujo en Galicia, Barcelona y Escocia.</p>
      <a class="entrar-casa" href="eire.html">Entrar en Eire Eventos</a>
    </div>
  </div>
  <div class="sombra-cordon" aria-hidden="true"></div>
  <div class="cara cara-verida">
    <img class="foto" src="img/verida-hero.jpg" alt="Laura Leal, fundadora de Estudio Vérida">
    <div class="contenido">
      <img class="sello-cara" src="img/logo-verida-blanco.png" alt="">
      <p class="casa-nombre">Estudio Vérida</p>
      {frase(FRASES_VERIDA)}
      <p class="bajada">Estrategia y dirección creativa para negocios que quieren crecer.</p>
      <a class="entrar-casa" href="verida.html">Entrar en Estudio Vérida</a>
    </div>
  </div>
  <svg class="cordon" aria-hidden="true">
    <line stroke="rgba(0,0,0,.35)" stroke-width="3" stroke-linecap="round"/>
    <line stroke="#C9A96E" stroke-width="1.8" stroke-linecap="round"/>
    <line stroke="rgba(255,240,210,.55)" stroke-width=".8" stroke-linecap="round"/>
  </svg>
  <div class="medallon-caja">
    <button class="medallon" type="button" data-lado="verida" aria-label="Balancea el medallón para pasar de una casa a otra">
      <span class="anilla" aria-hidden="true"></span>
      <span class="disco" aria-hidden="true">
        <span class="lado lado-verida"><img src="img/logo-verida-blanco.png" alt=""></span>
        <span class="lado lado-eire"><img src="img/logo-eire-monograma.png" alt=""></span>
      </span>
    </button>
    <span class="pista" aria-hidden="true">Arrastra el medallón</span>
  </div>
</section>"""
    pagina = portada()
    pagina = re.sub(r'<section class="portada".*?</section>', lambda _: heroe_p, pagina, count=1, flags=re.S)
    pagina = pagina.replace("</head>", '<link rel="stylesheet" href="css/pendulo.css">\n</head>', 1)
    pagina = pagina.replace('<script src="js/main.js"></script>', '<script src="js/main.js"></script>\n<script src="js/pendulo.js"></script>', 1)
    return pagina


def portada_telon():
    """Variante de la portada: una costura fina se desliza con calma de una casa a otra."""
    import html as h
    import json
    import re

    def frase(lista):
        spans = "".join(f"<span>{h.escape(l)}</span>" for l in lista[0].split("\n"))
        return f'<p class="frase" data-frases="{h.escape(json.dumps(lista, ensure_ascii=False))}">{spans}</p>'

    def cara(clase, foto, alt, logo, nombre, frases, bajada, href, entrar, ir):
        return f"""
  <div class="cara {clase} activa">
    <div class="marco"><img src="img/{foto}.jpg" alt="{alt}"></div>
    <div class="contenido">
      <img class="sello-cara" src="img/{logo}.png" alt="">
      <p class="casa-nombre">{nombre}</p>
      {frase(frases)}
      <p class="bajada">{bajada}</p>
      <a class="entrar-casa" href="{href}">{entrar}</a>
    </div>
    <button class="rotulo" type="button" data-ir="{ir}">{nombre}</button>
  </div>"""

    heroe_t = f"""
<section class="telon" id="telon" data-casa="eire" aria-label="Elige casa">
  <h1 class="oculto">Laura Leal: Eire Eventos y Estudio Vérida</h1>
  {cara("cara-eire", "eire-hero", "Pareja de novios caminando por las Highlands escocesas", "logo-eire-monograma", "Eire Eventos", FRASES_EIRE, "Bodas y eventos de lujo en Galicia, Barcelona y Escocia.", "eire.html", "Entrar en Eire Eventos", "eire")}
  <div class="sombra-telon" aria-hidden="true"></div>
  {cara("cara-verida", "verida-hero", "Laura Leal, fundadora de Estudio Vérida", "logo-verida-blanco", "Estudio Vérida", FRASES_VERIDA, "Estrategia y dirección creativa para negocios que quieren crecer.", "verida.html", "Entrar en Estudio Vérida", "verida")}
  <div class="costura-viva">
    <span class="hilo" aria-hidden="true"></span>
    <button class="joya" type="button" aria-label="Desliza para pasar de Eire Eventos a Estudio Vérida">
      <span class="joya-halo" aria-hidden="true"></span>
      <span class="joya-cara joya-e" aria-hidden="true"><img src="img/logo-eire-monograma.png" alt=""></span>
      <span class="joya-cara joya-v" aria-hidden="true"><img src="img/logo-verida-blanco.png" alt=""></span>
      <span class="joya-corte" aria-hidden="true"></span>
      <svg class="joya-aro" viewBox="0 0 64 64" aria-hidden="true"><circle class="aro-fondo" cx="32" cy="32" r="31"/><circle class="aro-tiempo" cx="32" cy="32" r="31" pathLength="1"/></svg>
    </button>
  </div>
  <div class="indice" role="group" aria-label="Elige casa">
    <button type="button" data-ir="eire" aria-pressed="false">Eire Eventos</button>
    <span class="indice-linea" aria-hidden="true"><span></span></span>
    <button type="button" data-ir="verida" aria-pressed="false">Estudio Vérida</button>
  </div>
</section>"""
    pagina = portada()
    pagina = re.sub(r'<section class="portada".*?</section>', lambda _: heroe_t, pagina, count=1, flags=re.S)
    pagina = pagina.replace("</head>", '<link rel="stylesheet" href="css/telon.css">\n</head>', 1)
    pagina = pagina.replace('<script src="js/main.js"></script>', '<script src="js/main.js"></script>\n<script src="js/telon.js"></script>', 1)
    return pagina


# La portada oficial (index) se arma en paginas_movil.py: telón en ordenador y mitades apiladas en móvil.
# Aquí queda el telón en su propia URL. Antes: la portada oficial era la variante "telón" (la que gustó). Se deja también en su
# propia URL por compatibilidad, y las otras dos variantes quedan solo como comparación,
# sin enlazar desde ningún sitio.
PAGINAS = {
    "index-telon": portada_telon,
    "index-clasico": portada,
    "index-pendulo": portada_pendulo,
    "sobre-laura": sobre_laura,
    "contacto": contacto,
}
