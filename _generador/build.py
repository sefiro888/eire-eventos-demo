# -*- coding: utf-8 -*-
"""Genera todas las páginas HTML de la web en la carpeta del proyecto.

Uso:  python _generador/build.py
Edita los textos en paginas_*.py y vuelve a ejecutar este script.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.dirname(AQUI)

import paginas_generales
import paginas_eire
import paginas_verida
import paginas_movil

total = 0
for modulo in (paginas_generales, paginas_eire, paginas_verida, paginas_movil):
    for nombre, funcion in modulo.PAGINAS.items():
        html = funcion()
        with open(os.path.join(RAIZ, f"{nombre}.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        total += 1
        print(f"{nombre}.html  {len(html) // 1024} KB")
print(f"{total} páginas generadas")
