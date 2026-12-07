# -*- coding: utf-8 -*-
"""Crea las tres imágenes de vista previa (1200x630) que salen al compartir el enlace por WhatsApp,
redes y mensajes: portada (las dos casas), Eire Eventos y Estudio Vérida.

Uso:  python _generador/crear_og.py
"""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(RAIZ, "img")
W, H = 1200, 630
ORO = (232, 211, 165)
FUENTES = "C:/Windows/Fonts/"


def fuente(nombre, tam):
    return ImageFont.truetype(FUENTES + nombre, tam)


def abrir(nombre, modo="RGB"):
    return Image.open(os.path.join(IMG, nombre)).convert(modo)


def recortar(im, ancho, alto, cy=0.5, cx=0.5):
    return ImageOps.fit(im, (ancho, alto), Image.LANCZOS, centering=(cx, cy))


def degradado_vertical(ancho, alto, arriba, abajo, desde=0.0, hasta=1.0):
    """Capa negra/verde con opacidad creciente entre dos alturas (0..1)."""
    capa = Image.new("RGBA", (ancho, alto))
    px = capa.load()
    for y in range(alto):
        t = min(1, max(0, (y / alto - desde) / (hasta - desde)))
        a = int(arriba + (abajo - arriba) * t)
        for x in range(ancho):
            px[x, y] = (0, 0, 0, a)
    return capa


def texto_centrado(d, xy, txt, fnt, fill, ancla="mm", sombra=True):
    if sombra:
        d.text((xy[0] + 1, xy[1] + 2), txt, font=fnt, fill=(0, 0, 0, 150), anchor=ancla)
    d.text(xy, txt, font=fnt, fill=fill, anchor=ancla)


def logo(nombre, alto):
    im = abrir(nombre, "RGBA")
    return im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)


def guardar(im, nombre):
    ruta = os.path.join(IMG, nombre)
    im.convert("RGB").save(ruta, "JPEG", quality=84, optimize=True, progressive=True)
    print(nombre, os.path.getsize(ruta) // 1024, "KB")


def portada():
    lienzo = Image.new("RGB", (W, H), (0, 0, 0))
    mitad = W // 2
    eire = recortar(abrir("eire-hero.jpg"), mitad, H, 0.45)
    verida = recortar(abrir("verida-hero.jpg"), mitad, H, 0.10)
    verida = ImageOps.grayscale(verida)
    verida = ImageEnhance.Contrast(verida).enhance(1.12).convert("RGB")
    lienzo.paste(eire, (0, 0))
    lienzo.paste(verida, (mitad, 0))
    lienzo = lienzo.convert("RGBA")
    lienzo.alpha_composite(degradado_vertical(W, H, 25, 170, 0.0, 1.0))
    lienzo.alpha_composite(degradado_vertical(W, H, 0, 150, 0.45, 0.75))
    arriba = degradado_vertical(W, H, 150, 0, 0.0, 0.28)
    lienzo.alpha_composite(arriba)
    d = ImageDraw.Draw(lienzo)
    d.line([(mitad, 0), (mitad, H)], fill=ORO + (255,), width=2)
    # Arriba: cada casa con su logo
    le, lv = logo("logo-eire-monograma.png", 66), logo("logo-verida-blanco.png", 56)
    lienzo.alpha_composite(le, (mitad // 2 - le.width // 2, 34))
    lienzo.alpha_composite(lv, (mitad + mitad // 2 - lv.width // 2, 39))
    d = ImageDraw.Draw(lienzo)
    texto_centrado(d, (mitad // 2, 132), "Eire Eventos", fuente("georgia.ttf", 32), (240, 215, 140, 255))
    texto_centrado(d, (mitad + mitad // 2, 132), "Estudio Vérida", fuente("georgia.ttf", 32), (255, 255, 255, 255))
    # Abajo: el titular, con las caras libres
    f1, f2 = fuente("georgia.ttf", 74), fuente("georgiai.ttf", 74)
    a, b = "Dos casas. ", "Una misma mirada."
    ancho = d.textlength(a, font=f1) + d.textlength(b, font=f2)
    x0 = (W - ancho) / 2
    texto_centrado(d, (x0, 505), a, f1, (255, 255, 255, 255), "lm")
    texto_centrado(d, (x0 + d.textlength(a, font=f1), 505), b, f2, (255, 255, 255, 255), "lm")
    texto_centrado(d, (mitad, 579), "L A U R A   L E A L   ·   B O D A S ,   E V E N T O S   Y   N E G O C I O S", fuente("segoeui.ttf", 17), ORO + (255,))
    guardar(lienzo, "og-portada.jpg")


def casa(salida, foto, cy, gris, logo_png, alto_logo, nombre, frase, bajada, color_nombre, alinear="izq"):
    im = recortar(abrir(foto), W, H, cy)
    if gris:
        im = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.1).convert("RGB")
    im = im.convert("RGBA")
    im.alpha_composite(degradado_vertical(W, H, 40, 225, 0.25, 1.0))
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle([0, 0, 640, H], fill=(0, 0, 0, 105))
    im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(120)))
    lg = logo(logo_png, alto_logo)
    x = 78
    im.alpha_composite(lg, (x, 100))
    d = ImageDraw.Draw(im)
    texto_centrado(d, (x, 100 + alto_logo + 46), nombre, fuente("segoeui.ttf", 28), color_nombre, "lm")
    texto_centrado(d, (x, 100 + alto_logo + 112), frase[0], fuente("georgia.ttf", 66), (255, 255, 255, 255), "lm")
    texto_centrado(d, (x, 100 + alto_logo + 190), frase[1], fuente("georgia.ttf", 66), (255, 255, 255, 255), "lm")
    texto_centrado(d, (x, H - 60), bajada, fuente("segoeui.ttf", 27), (255, 255, 255, 235), "lm")
    d.line([(x, H - 104), (x + 90, H - 104)], fill=ORO + (255,), width=2)
    guardar(im, salida)


if __name__ == "__main__":
    portada()
    casa("og-eire.jpg", "eire-hero.jpg", 0.4, False, "logo-eire-monograma.png", 86, "Eire Eventos",
         ("Vuestra boda,", "sin preocupaciones."), "Bodas y eventos de lujo en Galicia, Barcelona y Escocia",
         (240, 215, 140, 255))
    casa("og-verida.jpg", "verida-hero.jpg", 0.36, True, "logo-verida-blanco.png", 74, "Estudio Vérida",
         ("¿Tu negocio", "pide más?"), "Estrategia y dirección creativa para negocios que quieren crecer",
         (255, 255, 255, 255))
