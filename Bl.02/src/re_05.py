import re

texto_log = """
error para usuario=admin
ok para usuario=invitado
error para usuario=root
"""

patron = r"usuario=(\w+)"

lista_usuarios = re.findall(patron, texto_log)

print("Usuarios encontrados:")
print(lista_usuarios)