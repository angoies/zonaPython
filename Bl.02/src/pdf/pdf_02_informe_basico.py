from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

print("Creando reporte.pdf...")

# Definimos el tamaño de página A4
c = canvas.Canvas("reporte.pdf", pagesize=A4)
ancho, alto = A4  # (595.27, 841.89)

# --- TÍTULO ---
c.setFont("Helvetica-Bold", 16)
c.drawString(50, alto - 50, "Informe Diario de Servidores")

# Fecha de generación alineada a la derecha
fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M")
c.setFont("Helvetica", 10)
c.setFillColor(colors.grey)
c.drawRightString(ancho - 50, alto - 50, f"Generado: {fecha_actual}")

# --- LÍNEA SEPARADORA ---
c.setStrokeColor(colors.darkblue)
c.setLineWidth(1.5)
c.line(50, alto - 60, ancho - 50, alto - 60)

# --- CUERPO DEL INFORME ---
c.setFont("Helvetica", 12)

# Color rojo para errores
c.setFillColor(colors.red)
c.drawString(50, alto - 100, "Estado de 'servidor-db-01': ERROR")

# Color verde oscuro para estados correctos
c.setFillColor(colors.darkgreen)
c.drawString(50, alto - 120, "Estado de 'servidor-web-01': OK")

# Volvemos al color negro por defecto
c.setFillColor(colors.black)
c.drawString(50, alto - 140, "Estado de 'servidor-proxy': OK")

# Guardamos el PDF
c.save()
print("'reporte.pdf' creado con éxito.")