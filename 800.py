import json
import csv
from pathlib import Path

# Definir rutas
JSON_PATH = Path("data/persona.json")
CSV_PATH = Path("data/persona.csv")

# Crear el directorio 'data' si no existe
JSON_PATH.parent.mkdir(exist_ok=True)

# Datos de ejemplo y creación del JSON
persona_data = {"id": 101, "nombre": "Elon"}
JSON_PATH.write_text(json.dumps(persona_data), encoding='utf-8')

# 1) Leer el archivo JSON
with JSON_PATH.open('r', encoding='utf-8') as f:
    data_from_json = json.load(f)

# 2) Crear el archivo CSV
fieldnames = ['id', 'nombre']
row_data = [{'id': data_from_json['id'], 'nombre': data_from_json['nombre']}]

with CSV_PATH.open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    
    # Escribir cabecera
    writer.writeheader()
    
    # Escribir la fila
    writer.writerows(row_data)

print(f"JSON leído: {data_from_json}")
print(f"CSV creado exitosamente en: {CSV_PATH.resolve()}")

# Opcional: imprimir el contenido del CSV para verificar
# print("\nContenido de persona.csv:")
# print(CSV_PATH.read_text())