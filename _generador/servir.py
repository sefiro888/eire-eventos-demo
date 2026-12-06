# -*- coding: utf-8 -*-
"""Servidor local de la demo, sin caché: cada recarga muestra siempre la última versión.

Uso (desde la carpeta del proyecto):  python _generador/servir.py
Abre http://localhost:8765
"""
import functools
import http.server
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class SinCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()


if __name__ == "__main__":
    manejador = functools.partial(SinCache, directory=RAIZ)
    http.server.ThreadingHTTPServer(("127.0.0.1", 8765), manejador).serve_forever()
