import re

texto_log = (
    "INFO: OK. ERROR [123] Fichero. "
    "WARNING: Temp. ERROR [404] No."
)

patron = r"ERROR \[\d{3}\]"
match = re.search(patron, texto_log)


if match:
    print(f"Encontrado: {match.group()}")
else:
    print("No se ha encontrado.")


codigos = re.findall(patron, texto_log)

if codigos:
    # print(f"Encontrado: {codigos.group()}")
    print(codigos)
else:
    print("No se ha encontrado.")
