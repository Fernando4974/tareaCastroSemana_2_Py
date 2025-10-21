from datetime import datetime
from zoneinfo import ZoneInfo

# 1) Crear un datetime naive
dt_naive = datetime(2025, 10, 20, 10, 30, 0)
print(f"Datetime Naive: {dt_naive}")

# 2) Definir la zona horaria
zona_bogota = ZoneInfo('America/Bogota')

# 3) Convertir el datetime a la zona horaria (hacerlo aware)
dt_bogota = dt_naive.replace(tzinfo=zona_bogota)

# 4) Mostrar en formato ISO 8601
iso_format = dt_bogota.isoformat()

print(f"Datetime con zona 'America/Bogota': {dt_bogota}")
print(f"Resultado en formato ISO 8601: {iso_format}")