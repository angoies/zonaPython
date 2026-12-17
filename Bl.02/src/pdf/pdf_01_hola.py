from reportlab.pdfgen import canvas

print("Creando PDF simple...")

# 1. Creamos un Canvas indicando el nombre del fichero de salida
c = canvas.Canvas("hola.pdf")

# 2. Dibujamos una cadena de texto en las coordenadas (x=100, y=800)
# (100, 800) está cerca de la esquina superior izquierda
c.drawString(100, 800, "¡Hola Mundo! Este es mi primer PDF.")

# 3. Guardamos el fichero (paso obligatorio para escribir los cambios)
c.save()

print("PDF 'hola.pdf' creado con éxito.")