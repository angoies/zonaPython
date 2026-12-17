import json

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

# Cargamos los datos del inventario
with open("inventario.json", "r", encoding="utf-8") as f:
    servidores = json.load(f)

# Creamos el documento
doc = SimpleDocTemplate("reporte_tabla.pdf", pagesize=A4)
estilos = getSampleStyleSheet()
elementos = []

# 1. Título y párrafo introductorio
elementos.append(Paragraph("Informe de Inventario de Red (Platypus)", estilos["Title"]))
elementos.append(Spacer(1, 12))
elementos.append(
    Paragraph(
        "Listado actualizado de los servidores gestionados en la infraestructura.",
        estilos["Normal"],
    )
)
elementos.append(Spacer(1, 20))

# 2. Preparamos los datos de la tabla (primera fila = encabezados)
datos_tabla = [["Hostname", "Dirección IP", "Sistema Operativo"]]
for s in servidores:
    datos_tabla.append([s.get("hostname", "N/A"), s.get("ip", "N/A"), s.get("os", "N/A")])

# 3. Creamos y estilizamos la tabla
tabla = Table(datos_tabla, colWidths=[150, 130, 180])
tabla.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e79")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f2f2")]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 6),
        ]
    )
)
elementos.append(tabla)

# 4. Construimos el PDF (Platypus gestiona saltos de página automáticamente)
doc.build(elementos)
print("Informe con tabla 'reporte_tabla.pdf' generado con éxito.")