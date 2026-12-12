import re

texto = """
El servidor 192.168.1.1 está OK.
El router 10.0.0.1 está caído.
El DNS público 8.8.8.8 funciona.
La IP 999.999.999.999 no es válida.
"""

patron_ip = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"

lista_de_ips = re.findall(patron_ip, texto)

if lista_de_ips:
    print(f"Se han encontrado {len(lista_de_ips)} IPs:")
    for ip in lista_de_ips:
        print(f" {ip}")
else:
    print("No se encontraron IPs.")