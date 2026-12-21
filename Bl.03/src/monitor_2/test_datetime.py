from datetime import datetime

fecha = datetime.now().astimezone().isoformat(timespec="seconds")
print(fecha)