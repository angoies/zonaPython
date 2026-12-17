import json
import os
import sys

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

FICHERO_JSON = "inventario.json"
FICHERO_PDF = "reporte_inventario.pdf"

def dibujar_cabecera(c, ancho, alto, num_pagina):
    """Dibuja la cabecera y el número de página en el lienzo."""
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.black)
    c.drawString(50, alto - 50, "Informe de Inventario de Red")
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.grey)
    c.drawRightString(ancho - 50, alto - 50, f"Página {num_pagina}")
    c.line(50, alto - 60, ancho - 50, alto - 60)
    c.setFont("Helvetica", 11)
    c.setFillColor(colors.black)


# 1. Cargamos los datos del JSON
if not os.path.exists(FICHERO_JSON):
    print(f"Error: Falta el fichero {FICHERO_JSON}")
    sys.exit(1)

with open(FICHERO_JSON, "r", encoding="utf-8") as f:
    datos_inventario = json.load(f)

# 2. Creamos el PDF
c = canvas.Canvas(FICHERO_PDF, pagesize=A4)
ancho, alto = A4
pagina = 1

dibujar_cabecera(c, ancho, alto, pagina)

# 3. Iteramos sobre los datos
posicion_y = alto - 90
margen_inferior = 60

for servidor in datos_inventario:
    # Si nos acercamos al margen inferior, creamos una página nueva
    if posicion_y < margen_inferior:
        c.showPage()
        pagina += 1
        dibujar_cabecera(c, ancho, alto, pagina)
        posicion_y = alto - 90

    host = servidor.get("hostname", "N/A")
    ip = servidor.get("ip", "N/A")
    so = servidor.get("os", "N/A")

    linea_texto = f"Servidor: {host} | IP: {ip} | SO: {so}"
    c.drawString(50, posicion_y, linea_texto)

    # Bajamos 20 puntos para la siguiente línea
    posicion_y -= 20

# 4. Guardamos el PDF
c.save()
print(f"Informe '{FICHERO_PDF}' creado con {len(datos_inventario)} servidores.")