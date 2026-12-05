# -*- coding: utf-8 -*-
"""Páginas de Estudio Vérida: inicio de la casa y sus servicios."""
from plantilla import *

MIGA_V = [("Inicio", "index.html"), ("Estudio Vérida", "verida.html")]


def verida_inicio():
    servs = ""
    detalles = {
        "verida-estrategia": ["Redefinir tu visión", "Ordenar tus servicios", "Clarificar tu propuesta de valor", "Mejorar cómo te presentas y vendes"],
        "verida-mentorias": ["Mentorías de claridad", "Sesiones intensivas de enfoque", "Dirección creativa de lanzamientos", "También online"],
        "verida-eventos-boutique": ["Presentaciones y cierres de año", "Networking y masterclass", "Kits premium y ediciones sensoriales"],
        "verida-gestion": ["Asistencia virtual y office management", "Agendas, clientes y procesos", "Refuerzo en vacaciones o picos"],
    }
    textos = {
        "verida-estrategia": "No es hacerlo más bonito. Es hacerlo más claro, más sólido y más rentable.",
        "verida-mentorias": "Acompañamiento personalizado, también online, para ordenar ideas y lanzar con intención.",
        "verida-eventos-boutique": "Eventos cuidados, coherentes con tu marca y pensados para generar relaciones reales.",
        "verida-gestion": "Nos integramos como una extensión de tu negocio. Sin ruido, sin fricción.",
    }
    for s, n, f, _ in SERV_VERIDA:
        lis = "".join(f"<li>{x}</li>" for x in detalles[s])
        servs += f'<a class="verida-servicio" href="{s}.html"><h3>{n}</h3><p>{textos[s]}</p><ul>{lis}</ul><span class="mas">Ver el servicio completo</span></a>'
    cuerpo = f"""
<div class="verida">
<section class="mas-aire" style="padding-top:clamp(7rem,14vw,10rem)" aria-labelledby="verida-titulo">
  <div class="envoltorio verida-apertura">
    <div>
      <img class="logo" src="img/logo-verida-blanco.png" alt="Estudio Vérida">
      <h1 class="titulo" id="verida-titulo" style="font-size:clamp(2.4rem,4.6vw,4.1rem)">Tu negocio ya ha llegado lejos. ¿Y si ahora elevamos su valor?</h1>
      <p class="entradilla">Estudio Vérida ayuda a negocios en crecimiento a mejorar su posicionamiento, cómo se perciben y la experiencia que ofrecen, para atraer a un cliente de mayor nivel y aumentar su valor de mercado.</p>
      <p class="entradilla">No somos una agencia más. No llegamos para hacer cosas: llegamos para pensar con tu empresa.</p>
      <p style="margin-top:2rem;display:flex;gap:1rem;flex-wrap:wrap"><a class="btn" href="contacto.html?tipo=marca">Hablemos de tu negocio</a><a class="btn btn-sec" href="#servicios">Ver servicios</a></p>
    </div>
    <figure><img src="img/verida-laura-camisa.jpg" alt="Laura Leal sentada, retrato en blanco y negro"><figcaption>Laura Leal, fundadora</figcaption></figure>
  </div>
</section>

<section class="verida-frase envoltorio">
  <p>Muchas empresas no están fallando. Están mal enfocadas.</p>
  <span>Venden y trabajan mucho, pero su marca no está a la altura de lo que realmente son.</span>
</section>

<section class="mas-aire sin-arriba" id="servicios" aria-labelledby="verida-serv">
  <div class="envoltorio">
    <div class="cabeza-seccion"><h2 class="titulo t-l" id="verida-serv">En qué te ayudamos</h2><p class="suave">Toca cualquier servicio para ver todo lo que incluye y cómo trabajamos.</p></div>
    <div class="verida-servicios">{servs}</div>
  </div>
</section>

<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <h2 class="titulo t-l">Para quién es Vérida</h2>
    <ul class="para-quien revelar">
      <li><strong>Pymes en crecimiento</strong><span>Negocios que ya están en marcha pero saben que pueden jugar en otra liga.</span></li>
      <li><strong>Marcas sensibles y creativas</strong><span>Proyectos que quieren mostrarse con intención y vender sin forzarse.</span></li>
      <li><strong>Empresarios y creadoras</strong><span>Personas que buscan coherencia, presencia y belleza real.</span></li>
    </ul>
  </div>
</section>

{pasos("Cómo trabajamos", [
    ("Analizamos", "Tu propuesta, tu momento y lo que te frena."),
    ("Definimos", "El enfoque: qué ofreces, a quién y por qué deberían elegirte."),
    ("Ajustamos", "Cómo te presentas al mercado, desde el mensaje hasta la imagen."),
    ("Alineamos", "Mensaje, estructura y forma de vender, para crecer con criterio."),
])}

<section class="mas-aire sin-arriba">
  <div class="envoltorio verida-mosaico">
    <figure class="vm-1"><img src="img/verida-laura-sentada.jpg" alt="Laura Leal pensativa, retrato en blanco y negro" loading="lazy"></figure>
    <figure class="vm-2"><img src="img/verida-edimburgo.jpg" alt="Laura en una calle de Edimburgo" loading="lazy"><figcaption>Nueva oficina en Edimburgo</figcaption></figure>
    <figure class="vm-3"><img src="img/verida-joya.jpg" alt="Anillo de diamante en su estuche" loading="lazy"><figcaption>Comunicación para Isabel Suárez Joyería</figcaption></figure>
    <figure class="vm-4"><img src="img/verida-nordes.jpg" alt="Pasillo iluminado de una destilería" loading="lazy"><figcaption>Con proveedores como Nordés para ofrecer lo más exclusivo</figcaption></figure>
  </div>
</section>

<section class="verida-frase envoltorio">
  <p>Las marcas más poderosas no se fuerzan: se revelan.</p>
  <span>Laura Leal</span>
</section>
</div>
{llamada("¿Tu negocio está pidiendo un salto?", "Escríbenos y te enviamos la información sobre cómo trabajamos los nuevos proyectos.", "marca")}
"""
    return documento("Estudio Vérida | Estrategia y dirección creativa para negocios en crecimiento",
                     "Estudio Vérida: estrategia de marca, mentorías, dirección creativa, eventos boutique y gestión operativa para pymes.",
                     cuerpo, "verida", False, "verida")


def estrategia():
    c = heroe("verida-laura-oscuro", "Laura Leal apoyada en una pared, en blanco y negro", MIGA_V + [("Estrategia y posicionamiento", "")],
              "Estrategia y posicionamiento de marca", "Una marca sólida no se construye solo hacia fuera. Se construye desde dentro.")
    c += intro(
        "Durante mucho tiempo se ha hablado de marca como si fuera solo imagen: diseño, colores, presencia. Importante, sí. Pero insuficiente. En Estudio Vérida trabajamos la marca desde la estrategia empresarial, la coherencia y la toma de decisiones conscientes.",
        ["Ayudamos a pequeñas y medianas empresas que sienten que han crecido, o quieren crecer, pero necesitan orden, foco y dirección.",
         "Analizamos tu propuesta, definimos tu enfoque, ajustamos cómo te presentas al mercado y alineamos tu mensaje, tu estructura y tu forma de vender. Porque una marca sólida se basa en entender qué ofreces, a quién, por qué deberían elegirte y cómo sostener ese crecimiento en el tiempo."],
        [("Para quién", "Pymes y negocios que ya están en marcha"), ("Resultado", "Una marca más clara, más sólida y más rentable"),
         ("Formato", "Presencial u online"), ("Primer paso", "Una conversación sobre tu momento")],
        "Quiero trabajar mi estrategia", "contacto.html?tipo=marca&amp;servicio=Estrategia%20y%20posicionamiento")
    c += senales("¿Te suena alguna de estas frases?", [
        "Vendo y trabajo mucho, pero mi marca no está a la altura de lo que realmente somos.",
        "Tengo una imagen bonita, pero siento que no comunica nada.",
        "Mis servicios están mezclados y me cuesta explicar qué hago.",
        "Quiero atraer a un cliente de mayor nivel y no sé por dónde empezar.",
        "Hago más y más cosas, pero no avanzo con claridad.",
    ], "Ocurre más de lo que parece. No es falta de ideas: es falta de coherencia, de estructura y de alguien que lo vea desde fuera.")
    c += incluye("Qué trabajamos contigo", [
        ("Posicionamiento real", "Un lugar claro en el mercado, no un aspiracional vacío. Dónde estás, dónde quieres estar y cómo llegar."),
        ("Propuesta de valor y discurso", "Qué ofreces, a quién y por qué deberían elegirte, contado de forma que se entienda y se sienta."),
        ("Estructura de servicios", "Ordenamos tus servicios y tus prioridades. A veces el mayor avance es simplificar."),
        ("Percepción y experiencia de cliente", "Cómo te ve tu cliente en cada punto de contacto, y cómo elevar esa experiencia."),
        ("Cómo te presentas y cómo vendes", "Ajustamos tu forma de presentarte al mercado y de vender, para que deje de forzarse."),
        ("Decisiones con criterio", "Decisiones estratégicas alineadas con el momento real de tu negocio. Dejar de hacer lo que no suma también es estrategia."),
    ], casa="verida")
    c += """
<section class="mas-aire sin-arriba">
  <div class="envoltorio intro-grid">
    <div class="cuerpo">
      <h2 class="titulo t-l">Consultorio estratégico</h2>
      <p class="entradilla" style="margin-top:1.4rem">Espacios de consultoría y acompañamiento para empresas que necesitan parar, revisar y reordenar.</p>
      <p>Sesiones donde se piensa con calma, se baja el ruido externo y se toman decisiones con criterio. Porque crecer sin reflexión suele salir caro.</p>
      <p>Cuando todo pesa, la incertidumbre, las crisis, el ruido, es fácil frenar, posponer decisiones y dejar de invertir en tu propio proyecto. Muchas marcas se quedan estancadas no porque no tengan potencial, sino porque están solas en el proceso.</p>
    </div>
    <figure class="color"><img src="img/verida-negocio-lejos.jpg" alt="Pieza gráfica de Estudio Vérida: Tu negocio ya ha llegado lejos" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover"></figure>
  </div>
</section>"""
    c += pasos("Cómo trabajamos", [
        ("Analizamos", "Tu propuesta, tus servicios, tus clientes y el momento de tu negocio."),
        ("Definimos", "Tu enfoque: qué ofreces, a quién y por qué deberían elegirte."),
        ("Ajustamos", "Cómo te presentas al mercado: mensaje, discurso, imagen y experiencia."),
        ("Alineamos", "Mensaje, estructura y forma de vender, para avanzar con seguridad."),
    ], seccion_extra=" sin-arriba")
    c += cita("Cuando una empresa se entiende a sí misma, el mercado también lo hace.", "Estudio Vérida")
    c += faq([
        ("¿Con qué tipo de negocios trabajáis?", "Con negocios que ya están en marcha, pequeñas y medianas empresas que saben que pueden jugar en otra liga y quieren dejar de improvisar."),
        ("¿Me vais a rehacer el logo?", "No empezamos por el logo. Primero entendemos qué eres y qué ofreces. Muchas veces se puede ordenar una marca sin rehacerla entera."),
        ("¿Se puede hacer online?", "Sí. Puedes trabajar tu marca, tu posicionamiento y tus ventas desde casa o desde tu propio negocio."),
        ("¿Es lo mismo que una agencia de marketing?", "No. No llegamos para hacer más publicaciones ni más ruido. Llegamos para pensar con tu empresa y darle dirección."),
    ])
    c += relacionados(["verida-mentorias", "verida-eventos-boutique", "verida-gestion"])
    c += llamada("Tu empresa no necesita más esfuerzo. Necesita mejor dirección.", "Cuéntanos en qué punto está tu negocio y lo vemos con calma.", "marca", "Estrategia y posicionamiento", foto="verida-laura-mesa")
    return documento("Estrategia y posicionamiento de marca | Estudio Vérida", "Estrategia de marca para pymes: posicionamiento, propuesta de valor, estructura de servicios y ventas.", c, "verida", True, "verida")


def mentorias():
    c = heroe("verida-laura-negro", "Laura Leal sonriendo, retrato en blanco y negro", MIGA_V + [("Mentorías y dirección creativa", "")],
              "Mentorías y dirección creativa", "Una guía intensiva para dar forma a tu marca, tus ideas o tus lanzamientos más significativos.")
    c += intro(
        "En Estudio Vérida unimos visión estratégica, sensibilidad estética y dirección creativa para construir identidades coherentes, memorables y profundamente auténticas.",
        ["Cada acompañamiento es completamente personalizado. Trabajamos a tu lado para conceptualizar, estructurar y comunicar tu proyecto dentro de su propio universo, preservando siempre tu esencia.",
         "Desde la definición visual y narrativa hasta la gestión de colaboraciones, relaciones públicas o representación, nos convertimos en tu aliado creativo: tu dirección, tu soporte, tu voz estratégica."],
        [("Para quién", "Marcas, creadoras y empresarios que lanzan algo"), ("Formato", "Exprés o intensivo, presencial u online"),
         ("Incluye", "Visión, narrativa, lanzamiento y colaboraciones"), ("Plazas", "Limitadas en cada ciclo")],
        "Quiero una mentoría", "contacto.html?tipo=marca&amp;servicio=Mentor%C3%ADas%20y%20direcci%C3%B3n%20creativa")
    c += """
<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <h2 class="titulo t-l">Formatos</h2>
    <div class="formatos">
      <article class="formato"><h3>Mentoría de claridad</h3><p class="duracion">Para ordenar y decidir</p><p>Para ordenar ideas, definir tu visión y trazar un camino estratégico.</p><ul><li>Diagnóstico de tu momento</li><li>Visión y prioridades</li><li>Hoja de ruta clara</li></ul></article>
      <article class="formato"><h3>Dirección creativa de lanzamientos</h3><p class="duracion">Exprés o intensiva</p><p>Acompañamiento para dar forma a experiencias de marca únicas y lanzamientos con intención.</p><ul><li>Concepto y narrativa</li><li>Definición visual</li><li>Colaboraciones y relaciones públicas</li></ul></article>
      <article class="formato"><h3>Sesiones online</h3><p class="duracion">Estés donde estés</p><p>Trabaja tu marca, tu posicionamiento y tus ventas sin desplazamientos y sin perder tiempo.</p><ul><li>Mentorías estratégicas</li><li>Acompañamiento en ventas</li><li>Sesiones intensivas de enfoque</li></ul></article>
    </div>
  </div>
</section>"""
    c += incluye("Qué trabajamos en las mentorías", [
        ("Claridad estratégica", "Qué quieres construir, para quién y con qué prioridades. Sin fórmulas vacías ni discursos prestados."),
        ("Definición visual y narrativa", "La historia de tu marca y la forma en que se ve, para que cada pieza cuente lo mismo."),
        ("Lanzamientos con intención", "Cómo presentar tu proyecto para que se entienda, se sienta y se elija."),
        ("Colaboraciones y relaciones públicas", "Con quién aliarte y cómo, para amplificar tu marca con coherencia."),
        ("Representación", "Te acompañamos y representamos en colaboraciones cuando el proyecto lo necesita."),
        ("Comunicar y vender", "Cómo se comunica, se vende y se sostiene una marca en el tiempo, más allá de lo visual."),
    ], casa="verida")
    c += fotos("trio", [("verida-revista", "Café y revistas de moda sobre una mesa"), ("verida-moodboard", "Manos montando un moodboard"), ("verida-revistas-portatil", "Mujer trabajando con portátil y revistas")])
    c += """
<section class="mas-aire sin-arriba">
  <div class="envoltorio intro-grid">
    <div class="cuerpo">
      <h2 class="titulo t-l">Ciclo de mentorías y cursos</h2>
      <p class="entradilla" style="margin-top:1.4rem">Espacios cuidados, de mirada profunda y aplicación real, para marcas y profesionales que quieren ordenar su visión, afinar su posicionamiento y aprender a presentarse con coherencia, intención y elegancia.</p>
      <p>Trabajamos sobre lo esencial: la claridad estratégica, la experiencia que transmite una marca más allá de lo visual y la forma en la que se comunica, se vende y se sostiene en el tiempo.</p>
      <p>Con acompañamiento cercano, estructura clara y decisiones que se notan. Y como todo lo que hacemos en Vérida: limitado, pensado y con sentido.</p>
    </div>
    <aside class="resumen"><div class="ficha"><span class="sello" aria-hidden="true"></span><span class="filete" aria-hidden="true"></span><dl><dt>Para quién</dt><dd>Marcas y profesionales que quieren dar un paso más consciente</dd><dt>Plazas</dt><dd>Limitadas</dd><dt>Próximas fechas</dt><dd>Escríbenos y te avisamos</dd></dl><a class="btn btn-ficha" href="contacto.html?tipo=marca&amp;servicio=Mentor%C3%ADas%20y%20direcci%C3%B3n%20creativa"><span>Quiero información</span></a></div></aside>
  </div>
</section>"""
    c += pasos("Cómo es el acompañamiento", [
        ("Conversación inicial", "Nos cuentas tu proyecto y en qué punto estás."),
        ("Plan a tu medida", "Definimos el formato, los objetivos y el ritmo."),
        ("Sesiones de trabajo", "Trabajamos juntas cada parte, con tareas claras entre sesión y sesión."),
        ("Lanzamiento", "Te acompañamos hasta que tu proyecto sale al mundo."),
    ], seccion_extra=" sin-arriba")
    c += cita("Las marcas más poderosas no se fuerzan: se revelan. Y cuando lo hacen, todo cobra sentido.", "Laura Leal")
    c += faq([
        ("¿Las mentorías son online o presenciales?", "Las dos opciones. Muchas sesiones se hacen online, sin desplazamientos, con una visión clara y aplicable desde el primer día."),
        ("¿Para quién es la dirección creativa?", "Para quienes desean liderar la dirección creativa de su proyecto con una guía que aporte claridad, rumbo y una coherencia que se sienta en cada detalle."),
        ("¿Cuántas plazas hay en los ciclos?", "Pocas, a propósito. Los ciclos son limitados para poder acompañar de cerca a cada persona."),
    ])
    c += relacionados(["verida-estrategia", "verida-eventos-boutique", "verida-gestion"])
    c += llamada("¿Qué proyecto quieres lanzar?", "Cuéntanos tu idea y te proponemos el formato que mejor encaja.", "marca", "Mentorías y dirección creativa", foto="verida-moodboard-2")
    return documento("Mentorías y dirección creativa | Estudio Vérida", "Mentorías de claridad, dirección creativa de lanzamientos y sesiones online para marcas y creadoras.", c, "verida", True, "verida")


def boutique():
    c = heroe("verida-cena-luces", "Mesa larga de cena bajo luces cálidas", MIGA_V + [("Eventos boutique", "")],
              "Eventos boutique y experiencias de marca", "Diseñamos eventos con sentido estratégico, no eventos por imagen.")
    c += intro(
        "Eventos boutique, cuidados y coherentes con la marca, que posicionan, refuerzan la reputación y generan relaciones reales, no solo impacto momentáneo.",
        ["Un evento bien pensado habla más de una marca que cien publicaciones apresuradas. Se nota cuando un evento se hace con prisa, y se nota mucho cuando se hace con visión.",
         "Unimos estética, estrategia y experiencia sensorial para crear encuentros que ordenan, emocionan y proyectan."],
        [("Para quién", "Marcas y empresas que cuidan su imagen"), ("Formatos", "Cierres de año, presentaciones, networking y masterclass"),
         ("Producto", "Kits premium y ediciones sensoriales"), ("Producción", "Con el equipo de Eire Eventos")],
        "Pedir propuesta", "contacto.html?tipo=marca&amp;servicio=Evento%20boutique%20o%20experiencia%20de%20marca")
    c += incluye("Qué diseñamos", [
        ("Cierres de año", "Un punto final elegante y una oportunidad estratégica. Una escena que habla mejor que cualquier presentación: aquí seguimos, creciendo y apostando por lo que importa."),
        ("Presentaciones y lanzamientos", "Experiencias que hacen que tu producto o tu marca se entiendan, se sientan y se recuerden."),
        ("Networking y encuentros", "Espacios para conocer a otros empresarios y crear relaciones de verdad."),
        ("Masterclass", "Encuentros formativos con una estética y una experiencia cuidadas."),
        ("Experiencias sensoriales", "Aromas, luz, ritmo y entorno: lo que no se ve pero se percibe."),
        ("Colaboraciones exclusivas", "Trabajamos con proveedores como Nordés para ofrecer a nuestros clientes lo más exclusivo."),
    ], casa="verida")
    c += """
<section class="mas-aire sin-arriba">
  <div class="envoltorio verida-mosaico color">
    <figure class="vm-1"><img src="img/verida-mesa-velas.jpg" alt="Mesa de cena con velas negras y flores blancas" loading="lazy" style="filter:none"></figure>
    <figure class="vm-2"><img src="img/verida-nordes-bar.jpg" alt="Barra de un espacio de marca" loading="lazy"><figcaption>Visita a Casa Nordés</figcaption></figure>
    <figure class="vm-3"><img src="img/verida-nordes-cesta.jpg" alt="Cesta de productos gourmet" loading="lazy"><figcaption>Selección de producto</figcaption></figure>
    <figure class="vm-4"><img src="img/verida-nordes-mesa.jpg" alt="Mesa con productos y botellas" loading="lazy"><figcaption>Proveedores exclusivos para nuestros clientes</figcaption></figure>
  </div>
</section>"""
    c += """
<section class="mas-aire">
  <div class="envoltorio intro-grid">
    <div class="cuerpo">
      <h2 class="titulo t-l">Kits premium</h2>
      <p class="entradilla" style="margin-top:1.4rem">Piezas exclusivas que amplifican la identidad de marca y generan conexión emocional.</p>
      <p>Pensados como regalo para clientes y equipos, como detalle especial o como un autorregalo exclusivo. Cada kit se edita en unidades muy limitadas.</p>
    </div>
    <aside class="resumen"><div class="ficha"><span class="sello" aria-hidden="true"></span><span class="filete" aria-hidden="true"></span><dl><dt>Para</dt><dd>Regalos de empresa, clientes y ocasiones especiales</dd><dt>Unidades</dt><dd>Muy limitadas</dd></dl><a class="btn btn-ficha" href="contacto.html?tipo=marca&amp;servicio=Evento%20boutique%20o%20experiencia%20de%20marca"><span>Preguntar por los kits</span></a></div></aside>
  </div>
</section>"""
    c += pasos("Cómo creamos un evento boutique", [
        ("Objetivo", "Qué quiere decir tu marca con este evento y a quién."),
        ("Concepto", "La idea, la atmósfera y la experiencia de cada invitado."),
        ("Producción", "Espacio, proveedores y detalles, con el equipo de Eire."),
        ("El evento y después", "Lo vivimos contigo y valoramos qué ha dejado en tu marca."),
    ], seccion_extra=" sin-arriba")
    c += cita("Diseñamos eventos que ordenan, emocionan y proyectan.", "Estudio Vérida")
    c += faq([
        ("¿En qué se diferencia de los eventos de empresa de Eire?", "Eire organiza tu evento. Vérida lo piensa además como parte de tu estrategia de marca: qué tiene que transmitir, a quién y qué debe dejar después."),
        ("¿Cuánto tiempo necesitáis para preparar una propuesta?", "Depende del evento. Para cierres de año hemos preparado propuestas exprés en 48 horas: escríbenos y lo vemos."),
        ("¿Dónde organizáis los eventos?", "En Galicia, Barcelona, Madrid y Edimburgo, y allí donde tu marca lo necesite."),
    ])
    c += relacionados(["eire-eventos-empresa", "verida-estrategia", "verida-mentorias"])
    c += llamada("¿Qué quiere contar tu marca?", "Cuéntanos la ocasión y te preparamos una propuesta.", "marca", "Evento boutique o experiencia de marca", foto="verida-nordes-mesa")
    return documento("Eventos boutique y experiencias de marca | Estudio Vérida", "Cierres de año, presentaciones, networking, masterclass y kits premium con sentido estratégico.", c, "verida", True, "verida")


def gestion():
    c = heroe("verida-laura-portatil", "Laura Leal trabajando con su portátil", MIGA_V + [("Gestión y apoyo operativo", "")],
              "Gestión y apoyo operativo", "Sin ruido. Sin fricción. Haciendo que las cosas pasen.")
    c += intro(
        "En el día a día, muchas empresas se ven absorbidas por tareas que, aunque necesarias, terminan restando foco a lo realmente importante: crecer, decidir y avanzar. Por eso hemos creado una línea de servicio centrada en la gestión y el apoyo operativo.",
        ["A través de nuestro servicio de asistencia virtual y office management virtual, asumimos la carga operativa que se acumula cuando falta personal o cuando un proyecto se intensifica.",
         "Nos integramos como una extensión natural del negocio, con una forma de trabajar ordenada, discreta y resolutiva."],
        [("Para quién", "Negocios que quieren estructura sin complicarse"), ("Formato", "Asistencia virtual y office management virtual"),
         ("Cuándo", "De forma continua o en momentos puntuales"), ("Resultado", "Menos fuegos que apagar, más tiempo para lo importante")],
        "Necesito apoyo", "contacto.html?tipo=marca&amp;servicio=Gesti%C3%B3n%20y%20apoyo%20operativo")
    c += senales("¿Cuándo te ayudamos?", [
        "Tu equipo necesita, y merece, sus vacaciones, pero los clientes no desaparecen.",
        "Hay una baja y las tareas se acumulan.",
        "Un proyecto se intensifica y no llegas a todo.",
        "Tu negocio crece y necesitas estructura, pero no un departamento entero.",
        "Sientes que los días no te dan para más.",
    ], "Si en tu empresa hay margen para trabajar mejor, no más, probablemente podemos ayudarte.")
    c += incluye("Dónde aportamos valor", [
        ("Agendas", "Organización y gestión de agendas, citas y reuniones."),
        ("Soporte administrativo", "Tareas administrativas y seguimiento para que nada se quede por el camino."),
        ("Clientes y procesos internos", "Coordinación de clientes y de los procesos del día a día."),
        ("Marketing y eventos", "Apoyo en acciones de marketing y en la organización de eventos."),
        ("Proyectos puntuales", "Organización y ejecución de proyectos concretos, de principio a fin."),
        ("Refuerzo en picos", "Cobertura de bajas y vacaciones y refuerzo en momentos de carga o crecimiento."),
    ], casa="verida")
    c += fotos("trio", [("verida-mood-working", "Portátil y café sobre una mesa"), ("verida-teclado", "Manos escribiendo en un portátil"), ("verida-terraza", "Portátil en una terraza")])
    c += pasos("Cómo empezamos", [
        ("Hablamos", "Nos cuentas qué tareas te están quitando foco."),
        ("Definimos", "Qué asumimos, con qué herramientas y con qué ritmo."),
        ("Nos integramos", "Empezamos a trabajar como parte de tu equipo."),
        ("Revisamos", "Ajustamos sobre la marcha para que todo fluya."),
    ], seccion_extra=" sin-arriba")
    c += cita("Menos fuegos que apagar, más tiempo para lo importante. Y sí, para que tú también puedas desconectar un poco.", "Estudio Vérida")
    c += faq([
        ("¿El servicio es presencial o virtual?", "Es un servicio de asistencia virtual y office management virtual, así que podemos trabajar contigo estés donde estés."),
        ("¿Puedo contratarlo solo para el verano o una baja?", "Sí. Está pensado tanto para momentos puntuales como para un apoyo continuo."),
        ("¿Qué tipo de tareas asumís?", "Agendas, soporte administrativo, coordinación de clientes y procesos, apoyo en marketing y eventos, y proyectos puntuales."),
    ])
    c += relacionados(["verida-estrategia", "verida-mentorias", "verida-eventos-boutique"])
    c += llamada("¿Hablamos con calma?", "Cuéntanos qué te está quitando tiempo y vemos cómo ayudarte.", "marca", "Gestión y apoyo operativo", foto="verida-escritorio")
    return documento("Gestión y apoyo operativo | Estudio Vérida", "Asistencia virtual y office management: agendas, administración, clientes, procesos y refuerzo en vacaciones.", c, "verida", True, "verida")


PAGINAS = {
    "verida": verida_inicio,
    "verida-estrategia": estrategia,
    "verida-mentorias": mentorias,
    "verida-eventos-boutique": boutique,
    "verida-gestion": gestion,
}
