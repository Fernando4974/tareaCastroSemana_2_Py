from pathlib import Path

# Definir la ruta del archivo
FILE_PATH = Path("data/notas2.txt")

# Crear el directorio 'data' si no existe
FILE_PATH.parent.mkdir(exist_ok=True)

# 1) Escribir el archivo con tres floats
notas_str = "4.5\n3.8\n5.0\n"
FILE_PATH.write_text(notas_str, encoding='utf-8')
print(f"Archivo creado en: {FILE_PATH.resolve()}")

# 2) Leer el archivo y calcular el promedio
try:
    # Leer el contenido, dividir por líneas y convertir a float
    notas = [float(linea.strip()) for linea in FILE_PATH.read_text(encoding='utf-8').splitlines() if linea.strip()]
    
    if notas:
        promedio = sum(notas) / len(notas)
        # Mostrar el promedio con 2 decimales
        print(f"Promedio: {promedio:.2f}")
    else:
        print("Error: El archivo está vacío.")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo {FILE_PATH}")
except ValueError:
    print("Error: El archivo contiene valores que no son números.")