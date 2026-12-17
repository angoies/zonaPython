import psutil

cpu = psutil.cpu_percent(interval=1)
memoria = psutil.virtual_memory()
disco = psutil.disk_usage("/")

print(f"CPU: {cpu:.1f} %")
print(f"RAM: {memoria.percent:.1f} %")
print(f"Disco /: {disco.percent:.1f} %")
print(f"RAM total: {memoria.total / 1024**3:.2f} GiB")
print(f"RAM disponible: {memoria.available / 1024**3:.2f} GiB")