from pypdf import PdfReader

lector = PdfReader("reporte_tabla.pdf")
print(f"Número total de páginas: {len(lector.pages)}\n")

for i, pagina in enumerate(lector.pages, start=1):
    print(f"--- Página {i} ---")
    print(pagina.extract_text())