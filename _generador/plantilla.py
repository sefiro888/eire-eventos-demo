# -*- coding: utf-8 -*-
"""Piezas comunes: cabecera, menú, pie y bloques reutilizables de las páginas."""

SITIO = "Laura Leal"
WA = "https://wa.me/34663435548"
EMAIL = "eventoseire@gmail.com"

SERV_EIRE = [
    # slug, nombre corto, frase, imagen
    ("eire-diseno-decoracion", "Diseño y decoración", "Un estilo, una paleta y un hilo conductor que hablan de vosotros.", "eire-mesa-otono"),
    ("eire-organizacion", "Organización integral", "Del primer café al último baile, nos encargamos de todo.", "eire-bosque"),
    ("eire-coordinacion", "Coordinación del día B", "Vosotros disfrutáis. Los tiempos y los proveedores son cosa nuestra.", "eire-luces"),
    ("eire-bodas-destino", "Bodas en Galicia y Escocia", "Pazos, castillos y paisajes con alma celta.", "eire-highlands"),
    ("eire-eventos-empresa", "Eventos de empresa", "Presentaciones, colecciones, cierres de año y jornadas.", "empresa-invernadero"),
    ("eire-extras", "Extras y momentos previos", "Despedidas, beauty party y asesoramiento del vestido.", "extra-tocado"),
]
SERV_VERIDA = [
    ("verida-estrategia", "Estrategia y posicionamiento", "Más claro, más sólido y más rentable.", "verida-laura-oscuro"),
    ("verida-mentorias", "Mentorías y dirección creativa", "Una guía para dar forma a tu marca y tus lanzamientos.", "verida-laura-negro"),
    ("verida-eventos-boutique", "Eventos boutique", "Eventos con sentido estratégico, no por imagen.", "verida-cena-luces"),
    ("verida-gestion", "Gestión y apoyo operativo", "Sin ruido, sin fricción, haciendo que las cosas pasen.", "verida-laura-portatil"),
]
TODOS = {s[0]: s for s in SERV_EIRE + SERV_VERIDA}
TODOS["eire-bodas-reales"] = ("eire-bodas-reales", "Bodas reales y editoriales", "Historias, fotos y la editorial Inefable.", "eire-silueta")


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cabecera(actual=""):
    def cur(slug):
        return ' aria-current="page"' if actual == slug else ""
    lista_e = SERV_EIRE + [TODOS["eire-bodas-reales"]]

    def mega(lista, clase, logo, nombre, lema, href):
        fotos = "".join(f'<img src="img/{i}.jpg" alt="" loading="lazy"{" class=activa" if k == 0 else ""}>' for k, (s, n, f, i) in enumerate(lista))
        fotos += f'<p class="mega-leyenda"><em>{lista[0][1]}</em><span>{lista[0][2]}</span></p>'
        items = "".join(f'<li style="--i:{k}"><a href="{s}.html" data-i="{k}" data-n="{n}" data-f="{f}"><strong>{n}</strong><span>{f}</span></a></li>' for k, (s, n, f, i) in enumerate(lista))
        return f"""<div class="mega {clase}">
          <div class="mega-foto" aria-hidden="true">{fotos}</div>
          <div class="mega-cuerpo">
            <a class="mega-cabeza" href="{href}"><img src="img/{logo}.png" alt=""><span><strong>{nombre}</strong><span>{lema}</span></span></a>
            <ul class="mega-lista">{items}</ul>
            <p class="mega-pie"><span>¿Tenéis ya una fecha o una idea?</span><a href="contacto.html">Escríbenos</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></p>
          </div>
        </div>"""

    def panel_lista(lista, desde=0):
        return "".join(f'<li style="--i:{desde + k}"><a href="{s}.html">{n}</a></li>' for k, (s, n, *_) in enumerate(lista))

    return f"""
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera" id="cabecera">
  <a class="firma" href="index.html">Laura Leal</a>
  <nav aria-label="Principal">
    <ul class="menu">
      <li class="con-mega con-mega-eire"><a class="top" href="eire.html"{cur('eire')}>Eire Eventos<span class="chev" aria-hidden="true"></span></a>
        {mega(lista_e, "mega-eire", "logo-eire-monograma", "Todo Eire Eventos", "Bodas y eventos de lujo en Galicia, Barcelona y Escocia", "eire.html")}
      </li>
      <li class="con-mega con-mega-verida"><a class="top" href="verida.html"{cur('verida')}>Estudio Vérida<span class="chev" aria-hidden="true"></span></a>
        {mega(SERV_VERIDA, "mega-verida", "logo-verida-blanco", "Todo Estudio Vérida", "Estrategia y dirección creativa para negocios en crecimiento", "verida.html")}
      </li>
      <li><a class="top" href="sobre-laura.html"{cur('laura')}>Sobre Laura</a></li>
    </ul>
    <span class="menu-marca" aria-hidden="true"></span>
  </nav>
  <a class="boton-menu" href="contacto.html"{cur('contacto')}><span>Hablemos</span></a>
  <span class="progreso" aria-hidden="true"></span>
  <button class="boton-panel" id="abrir-panel" type="button" aria-expanded="false" aria-controls="panel">Menú</button>
</header>
<div class="panel" id="panel" role="dialog" aria-modal="true" aria-label="Menú">
  <div class="panel-barra"><a class="firma" href="index.html">Laura Leal</a><button class="cerrar-panel" id="cerrar-panel" type="button">Cerrar</button></div>
  <div class="panel-grid">
    <div class="bloque-eire">
      <h2 style="--i:0"><a href="eire.html"><img class="panel-foto" src="img/eire-highlands.jpg" alt="" loading="lazy"><img src="img/logo-eire-monograma.png" alt=""><span>Eire Eventos<small>Bodas y eventos de lujo</small></span></a></h2>
      <ul>{panel_lista(lista_e, 1)}</ul>
    </div>
    <div class="bloque-verida">
      <h2 style="--i:3"><a href="verida.html"><img class="panel-foto" src="img/verida-laura-negro.jpg" alt="" loading="lazy"><img src="img/logo-verida-blanco.png" alt=""><span>Estudio Vérida<small>Estrategia y dirección creativa</small></span></a></h2>
      <ul>{panel_lista(SERV_VERIDA, 4)}</ul>
    </div>
    <div class="bloque-laura">
      <h2 style="--i:8"><a href="sobre-laura.html"><img class="panel-foto" src="img/laura-galicia.jpg" alt="" loading="lazy"><span>Laura Leal<small>Su historia, dos casas y un mismo equipo</small></span></a></h2>
      <ul>
        <li style="--i:9"><a href="index.html">Inicio</a></li>
        <li style="--i:10"><a href="sobre-laura.html">Sobre Laura</a></li>
        <li style="--i:11"><a href="contacto.html">Contacto</a></li>
      </ul>
      <div class="otros"><a href="{WA}">WhatsApp</a></div>
    </div>
  </div>
</div>
"""


def pie():
    le = "".join(f'<li><a href="{s}.html">{n}</a></li>' for s, n, *_ in SERV_EIRE)
    lv = "".join(f'<li><a href="{s}.html">{n}</a></li>' for s, n, *_ in SERV_VERIDA)
    return f"""
<footer class="pie">
  <div class="envoltorio">
    <div class="pie-grid">
      <div>
        <div class="logos"><img src="img/logo-eire-monograma.png" alt="Eire Eventos"><img src="img/logo-verida-blanco.png" alt="Estudio Vérida"></div>
        <p>Dos casas, una misma mirada. Eire Eventos y Estudio Vérida son proyectos de Laura Leal.</p>
        <p style="margin-top:1rem"><a href="{WA}">+34 663 43 55 48</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <div><h2><a href="eire.html">Eire Eventos</a></h2><ul>{le}<li><a href="eire-bodas-reales.html">Bodas reales</a></li></ul></div>
      <div><h2><a href="verida.html">Estudio Vérida</a></h2><ul>{lv}</ul></div>
      <div><h2>Laura</h2><ul>
        <li><a href="sobre-laura.html">Sobre Laura</a></li>
        <li><a href="contacto.html">Contacto</a></li>
        <li><a href="https://www.instagram.com/eireeventos/" target="_blank" rel="noopener">@eireeventos</a></li>
        <li><a href="https://www.instagram.com/studioverida/" target="_blank" rel="noopener">@studioverida</a></li>
        <li><a href="https://www.instagram.com/eireedinburgh/" target="_blank" rel="noopener">@eireedinburgh</a></li>
        <li><a href="https://www.instagram.com/eire_barcelona/" target="_blank" rel="noopener">@eire_barcelona</a></li>
      </ul></div>
    </div>
    <div class="pie-base"><p>Galicia, Barcelona, Madrid y Edimburgo</p><p><a href="#contenido">Volver arriba</a></p></div>
  </div>
  <p class="pie-firma" aria-hidden="true">Laura Leal</p>
</footer>
<a class="flotante" href="{WA}" target="_blank" rel="noopener">Escríbenos por WhatsApp</a>
"""


VISOR = """
<dialog class="visor" id="visor" aria-label="Foto ampliada">
  <button class="cerrar" type="button">Cerrar</button>
  <button class="flecha ant" type="button" aria-label="Foto anterior">‹</button>
  <img alt="">
  <button class="flecha sig" type="button" aria-label="Foto siguiente">›</button>
  <p class="contador"></p>
</dialog>"""


SITIO = "https://sefiro888.github.io/eire-eventos-demo/"   # dirección pública de la web (cambiar al publicar en el dominio definitivo)


def imagen_compartir(titulo):
    """Imagen de vista previa (WhatsApp, redes): la de cada casa, o la de las dos juntas."""
    eire, verida = "Eire Eventos" in titulo, "Vérida" in titulo
    return "og-eire.jpg" if eire and not verida else "og-verida.jpg" if verida and not eire else "og-portada.jpg"


def etiquetas_compartir(titulo, descripcion):
    img = SITIO + "img/" + imagen_compartir(titulo)
    t = titulo.replace('"', "&quot;")
    return f"""<meta property="og:type" content="website">
<meta property="og:site_name" content="Laura Leal · Eire Eventos y Estudio Vérida">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{descripcion}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Eire Eventos y Estudio Vérida, dos casas con una misma mirada">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{descripcion}">
<meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#1f261c">"""


def documento(titulo, descripcion, cuerpo, tema="eire", heroe=True, actual="", galeria=False):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
{etiquetas_compartir(titulo, descripcion)}
<link rel="icon" href="img/logo-eire-monograma.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;1,6..96,400&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/estilo.css">
<link rel="stylesheet" href="css/lujo.css">
</head>
<body class="tema-{tema}" data-heroe="{'si' if heroe else 'no'}">
{cabecera(actual)}
<main id="contenido">
{cuerpo}
</main>
{pie()}
{VISOR if galeria else ''}
<script src="js/main.js"></script>
</body>
</html>
"""


# ---------- Bloques ----------

def heroe(img, alt, migas, titulo, entradilla="", logo="", corto=False, tag="h1", oscuro=False):
    m = "".join(f'<li><a href="{h}">{t}</a></li>' if h else f'<li aria-current="page">{t}</li>' for t, h in migas)
    lg = f'<img class="logo-heroe" src="img/{logo}" alt="">' if logo else ""
    ent = f'<p class="entradilla">{entradilla}</p>' if entradilla else ""
    return f"""
<section class="heroe{' heroe-corto' if corto else ''}"{' data-oscuro' if oscuro else ''}>
  <img src="img/{img}.jpg" alt="{alt}">
  <div class="envoltorio">
    <nav aria-label="Estás en"><ol class="migas">{m}</ol></nav>
    {lg}
    <{tag} class="titulo t-xxl">{titulo}</{tag}>
    {ent}
  </div>
</section>"""


def intro(lead, parrafos, resumen, cta_txt, cta_href):
    ps = "".join(f"<p>{p}</p>" for p in parrafos)
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in resumen)
    return f"""
<section class="mas-aire">
  <div class="envoltorio intro-grid">
    <div class="cuerpo"><p class="entradilla">{lead}</p>{ps}</div>
    <aside class="resumen" aria-label="En resumen"><div class="ficha"><span class="sello" aria-hidden="true"></span><span class="filete" aria-hidden="true"></span><dl>{dl}</dl><a class="btn btn-ficha" href="{cta_href}"><span>{cta_txt}</span></a></div></aside>
  </div>
</section>"""


def incluye(titulo, items, sub="", casa="eire", foto=None):
    """Qué incluye. Eire: una carta de boda junto a una foto en arco.
    Vérida: un índice editorial a todo el ancho."""
    s = f'<p class="suave" style="margin-top:1rem;max-width:52ch">{sub}</p>' if sub else ""
    if casa == "verida":
        filas = "".join(
            f'<li style="--i:{k}"><h3>{t}</h3><p>{d}</p></li>' for k, (t, d) in enumerate(items))
        return f"""
<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <div class="cabeza-seccion"><div><h2 class="titulo t-l">{titulo}</h2>{s}</div></div>
    <ul class="indice-verida revelar">{filas}</ul>
  </div>
</section>"""
    img, alt = foto or ("eire-flores-mesa", "Mesa de boda decorada con flores")
    platos = "".join(
        f'<li style="--i:{k}"><span class="adorno" aria-hidden="true"></span><h3>{t}</h3><p>{d}</p></li>'
        for k, (t, d) in enumerate(items))
    return f"""
<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <div class="cabeza-seccion"><div><h2 class="titulo t-l">{titulo}</h2>{s}</div></div>
    <div class="carta-eire revelar">
      <figure class="arco"><img src="img/{img}.jpg" alt="{alt}" loading="lazy"></figure>
      <div class="carta"><img class="carta-sello" src="img/logo-eire-monograma.png" alt="" aria-hidden="true"><ul>{platos}</ul></div>
    </div>
  </div>
</section>"""


def pasos(titulo, items, sub="", seccion_extra=""):
    lis = "".join(f'<li style="--i:{k}"><span class="paso-n" aria-hidden="true">{k + 1}</span><h3>{t}</h3><p>{d}</p></li>' for k, (t, d) in enumerate(items))
    s = f'<p class="suave" style="margin-top:1rem;max-width:52ch">{sub}</p>' if sub else ""
    return f"""
<section class="mas-aire{seccion_extra}">
  <div class="envoltorio">
    <h2 class="titulo t-l">{titulo}</h2>{s}
    <ol class="pasos revelar" style="--n:{min(len(items), 5)}">{lis}</ol>
  </div>
</section>"""


def cita(texto, autor, musgo=False):
    return f"""
<figure class="cita revelar{' cita-musgo' if musgo else ''}">
  <span class="cita-marca" aria-hidden="true"></span>
  <div class="envoltorio"><span class="cita-comilla" aria-hidden="true">“</span><blockquote>{texto}</blockquote><figcaption><span class="cita-filete" aria-hidden="true"></span>{autor}</figcaption></div>
</figure>"""


def faq(items, titulo="Preguntas frecuentes", sub=""):
    ds = "".join(f'<details style="--i:{k}"><summary>{q}<span class="faq-icono" aria-hidden="true"></span></summary><p>{a}</p></details>' for k, (q, a) in enumerate(items))
    return f"""
<section class="mas-aire">
  <div class="envoltorio faq-grid">
    <div class="faq-cabeza"><h2 class="titulo t-l">{titulo}</h2><p class="suave" style="margin-top:1rem">{sub or 'Si tu duda no está aquí, escríbenos y te contestamos personalmente.'}</p><a class="faq-escribir" href="contacto.html">Escríbenos tu pregunta</a></div>
    <div class="faq revelar" style="margin-top:0">{ds}</div>
  </div>
</section>"""


def relacionados(slugs, titulo="También te puede interesar"):
    cards = ""
    for s in slugs:
        _, n, f, img = TODOS[s]
        cards += f'<a href="{s}.html" style="--i:{len(cards) and cards.count("<a ")}"><figure><img src="img/{img}.jpg" alt="" loading="lazy"></figure><span class="rel-texto"><h3>{n}</h3><p>{f}</p><span class="rel-ver">Ver servicio</span></span></a>'
    return f"""
<section class="mas-aire sin-arriba">
  <div class="envoltorio">
    <h2 class="titulo t-m">{titulo}</h2>
    <div class="relacionados revelar">{cards}</div>
  </div>
</section>"""


def llamada(titulo, texto, tipo, servicio="", foto=None):
    from urllib.parse import quote
    q = f"contacto.html?tipo={tipo}" + (f"&amp;servicio={quote(servicio)}" if servicio else "")
    return f"""
<section class="llamada revelar">
  <img class="llamada-foto" src="img/{foto or ('verida-mesa-velas' if tipo == 'marca' else 'eire-velas')}.jpg" alt="" loading="lazy">
  <span class="llamada-marco" aria-hidden="true"></span>
  <div class="envoltorio">
    <span class="llamada-sello" aria-hidden="true"></span>
    <h2 class="titulo t-l">{titulo}</h2>
    <p>{texto}</p>
    <div class="acciones"><a class="btn" href="{q}">Cuéntanos tu idea</a><a class="btn btn-sec" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
</section>"""


def fotos(clase, imgs):
    tags = "".join(f'<figure style="--i:{k}"><img src="img/{i}.jpg" alt="{a}" loading="lazy"></figure>' for k, (i, a) in enumerate(imgs))
    return f'<section class="mas-aire sin-arriba"><div class="envoltorio {clase} revelar">{tags}</div></section>'


def senales(titulo, items, sub=""):
    lis = "".join(f'<li style="--i:{k}">{i}</li>' for k, i in enumerate(items))
    s = f'<p class="suave" style="margin-top:1rem">{sub}</p>' if sub else ""
    return f"""
<section class="mas-aire sin-arriba">
  <div class="envoltorio faq-grid">
    <div><h2 class="titulo t-l">{titulo}</h2>{s}</div>
    <ul class="senales revelar">{lis}</ul>
  </div>
</section>"""


def galeria(items, filtros=None):
    f = ""
    if filtros:
        f = '<div class="filtros" role="group" aria-label="Filtrar fotos">' + "".join(
            f'<button type="button" data-filtro="{k}" aria-pressed="{"true" if k == "todo" else "false"}">{v}</button>' for k, v in filtros) + "</div>"
    bs = "".join(f'<button type="button" data-tema="{t}"><img src="img/{i}.jpg" alt="{a}" loading="lazy"></button>' for i, a, t in items)
    return f + f'<div class="galeria">{bs}</div>'
