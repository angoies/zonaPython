import ipaddress

ip = input("Introduce una dirección IP: ")

try:
    ipaddress.ip_address(ip)
    print("IP válida")
except ValueError:
    print("IP no válida")