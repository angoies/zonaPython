import re

ip = input("Introduce una dirección IP: ")
patron = r"\d{1,3}(?:\.\d{1,3}){3}"

if re.fullmatch(patron, ip):
    print(f"El texto {ip} tiene formato de IPv4")
else:
    print(f"Formato incorrecto {ip}")