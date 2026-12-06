# -*- coding: utf-8 -*-
"""Dos portadas de prueba pensadas para el móvil (y que también funcionan en el ordenador).

  index-apilado.html  Dos mitades, una sobre otra. Al tocar una se abre y la otra se queda en banda.
  index-sellos.html   Pantalla completa de una casa; abajo, dos sellos para cambiar con una cortina dorada.
"""
import re

from paginas_generales import portada, portada_telon, FRASES_EIRE, FRASES_VERIDA

CASAS = {
    "eire": dict(foto="eire-hero", alt="Pareja de novios caminando por las Highlands escocesas", logo="logo-eire-monograma",
                 nombre="Eire Eventos", frases=FRASES_EIRE, bajada="Bodas y eventos de lujo en Galicia, Barcelona y Escocia.",
                 href="eire.html", entrar="Entrar en Eire Eventos"),
    "verida": dict(foto="verida-hero", alt="Laura Leal, fundadora de Estudio Vérida", logo="logo-verida-blanco",
                   nombre="Estudio Vérida", frases=FRASES_VERIDA, bajada="Estrategia y dirección creativa para negocios que quieren crecer.",
                   href="verida.html", entrar="Entrar en Estudio Vérida"),
}


def _frase(lista):
    return "".join(f"<span>{l}</span>" for l in lista[0].split("\n"))


def _montar(heroe, css, js):
    pagina = portada()
    pagina = re.sub(r'<section class="portada".*?</section>', lambda _: heroe, pagina, count=1, flags=re.S)
    pagina = pagina.replace("</head>", f'<link rel="stylesheet" href="css/{css}.css">\n</head>', 1)
    pagina = pagina.replace('<script src="js/main.js"></script>', f'<script src="js/main.js"></script>\n<script src="js/{js}.js"></script>', 1)
    return pagina


def portada_apilado():
    def mitad(clave, abierta):
        c = CASAS[clave]
        return f"""
  <div class="mitad mitad-{clave}{' abierta' if abierta else ''}" data-casa="{clave}">
    <img class="foto" src="img/{c['foto']}.jpg" alt="{c['alt']}">
    <div class="cuerpo">
      <img class="sello-m" src="img/{c['logo']}.png" alt="">
      <p class="nombre">{c['nombre']}</p>
      <p class="frase">{_frase(c['frases'])}</p>
      <p class="bajada">{c['bajada']}</p>
      <a class="entrar" href="{c['href']}">{c['entrar']}</a>
      <button class="abrir" type="button" data-abrir="{clave}">Toca para ver {c['nombre']}</button>
    </div>
  </div>"""

    heroe = f"""
<section class="apilado" id="apilado" data-casa="eire" aria-label="Elige casa">
  <h1 class="oculto">Laura Leal: Eire Eventos y Estudio Vérida</h1>
  {mitad("eire", True)}
  <span class="costura-a" aria-hidden="true"></span>
  {mitad("verida", False)}
</section>"""
    return _montar(heroe, "apilado", "apilado")


def portada_sellos():
    def capa(clave):
        c = CASAS[clave]
        return f"""
  <div class="capa capa-{clave}" data-casa="{clave}">
    <img class="foto" src="img/{c['foto']}.jpg" alt="{c['alt']}">
    <div class="cuerpo">
      <p class="nombre">{c['nombre']}</p>
      <p class="frase">{_frase(c['frases'])}</p>
      <p class="bajada">{c['bajada']}</p>
      <a class="entrar" href="{c['href']}">{c['entrar']}</a>
    </div>
  </div>"""

    def sello(clave):
        c = CASAS[clave]
        return f"""<button class="sello-b sello-{clave}" type="button" data-ir="{clave}" aria-pressed="{'true' if clave == 'eire' else 'false'}"><span class="disco"><img src="img/{c['logo']}.png" alt=""></span><span class="rotulo-b">{c['nombre']}</span></button>"""

    heroe = f"""
<section class="sellos" id="sellos" data-casa="eire" aria-label="Elige casa">
  <h1 class="oculto">Laura Leal: Eire Eventos y Estudio Vérida</h1>
  {capa("eire")}
  {capa("verida")}
  <span class="hilo-s" aria-hidden="true"></span>
  <div class="barra-sellos" role="group" aria-label="Elige casa">
    {sello("eire")}
    <span class="union" aria-hidden="true"></span>
    {sello("verida")}
  </div>
</section>"""
    return _montar(heroe, "sellos", "sellos")


def portada_oficial():
    """Portada oficial: el telón en ordenador y las dos mitades apiladas en móvil (hasta 760 px)."""
    movil = portada_apilado()
    sec = re.search(r'<section class="apilado".*?</section>', movil, flags=re.S).group(0)
    pagina = portada_telon()
    pagina = pagina.replace('<section class="telon"', sec + "\n\n" + '<section class="telon"', 1)
    pagina = pagina.replace('<body class="tema-eire"', '<body class="tema-eire portada-doble"', 1)
    pagina = pagina.replace("</head>", '<link rel="stylesheet" href="css/apilado.css">' + "\n" + "</head>", 1)
    pagina = pagina.replace('<script src="js/telon.js"></script>', '<script src="js/telon.js"></script>' + "\n" + '<script src="js/apilado.js"></script>' + chr(10) + '<script type="module" src="js/boton-metal.js"></script>', 1)
    return pagina


PAGINAS = {
    "index": portada_oficial,
    "index-apilado": portada_apilado,
    "index-sellos": portada_sellos,
}
