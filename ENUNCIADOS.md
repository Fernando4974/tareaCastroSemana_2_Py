# Enunciados — Complementario Semana 01

## e01_comprensiones.py
Caso de uso: Practicar comprensiones de listas, sets y diccionarios.

Requisitos:
1) Crear una **lista** con los cuadrados de los enteros **pares** entre 0 y 20 inclusive.
2) Crear un **set** con las primeras letras (en minúscula) de ['Ada','Linus','Guido','Python'].
3) Crear un **dict** con la forma `{n: n**3}` para `n` en 1..5.

Salida esperada:
- Imprime las tres estructuras (una por línea o con etiquetas).

## e02_merge_dicts.py
Caso de uso: Fusionar dos diccionarios sumando valores de claves repetidas.

Requisitos:
- Dados `d1` y `d2`, construir `out` tal que:
  - Si una clave existe en ambos, su valor sea la **suma** de ambos.
  - Si existe solo en uno, se conserva tal cual.
- Ejemplo: d1={'a':1,'b':2}, d2={'b':3,'c':4} -> {'a':1,'b':5,'c':4}.

Salida esperada:
- Imprimir `out`.

## e03_func_args_kwargs.py
Caso de uso: Implementar una función con `*args/**kwargs` y parámetro `factor`.

Requisitos:
- `suma_avanzada(*args, factor=1, **kwargs)`:
  - Suma **solo** los valores numéricos que reciba en `*args`.
  - Multiplica el total por `factor`.
  - Ignora `**kwargs` sin error.

Salida esperada:
- Imprimir el resultado para una llamada de ejemplo, p.ej. `suma_avanzada(1,2,3,factor=2)` -> 12.

## e04_scopes_closure.py
Caso de uso: Crear un contador con estado interno mediante *closure*.

Requisitos:
- `fabrica_contador()` debe retornar una función `inc()`.
- Cada vez que llames `inc()` debe devolver 1, luego 2, luego 3, ... (mantener estado).
- Debe usarse `nonlocal` para modificar el valor del cierre.

Salida esperada:
- Demostración llamando `inc()` varias veces e imprimiendo los resultados.

## e05_strings_slicing.py
Caso de uso: Practicar slicing y limpieza de cadenas.

Requisitos:
- Dada una cadena `s` (puede leerse con `input()`), imprimir:
  1) Los **últimos 4** caracteres de `s` (si tiene menos de 4, imprime lo que haya).
  2) La **cadena invertida**.
  3) La cadena **sin espacios** a los extremos (`strip()`).

Salida esperada:
- Imprimir cada resultado en una línea separada o con etiquetas claras.

## e06_datetime_tz.py
Caso de uso: Trabajar con `datetime` y zonas horarias.

Requisitos:
- Dado un `datetime` *naive* (sin `tzinfo`), convertirlo a la zona `'America/Bogota'` usando `zoneinfo`.
- Mostrar el resultado en formato ISO 8601 (`.isoformat()`).

Salida esperada:
- Imprimir el `datetime` con zona aplicada.

## e07_file_io_pathlib.py
Caso de uso: Escribir y leer archivos con `pathlib` y calcular un promedio.

Requisitos:
- Crear `data/notas2.txt` con tres líneas, cada una con un número (float).
- Leer el archivo, convertir los valores a `float` y calcular el **promedio**.
- Mostrar el promedio con **2 decimales**.

Salida esperada:
- `Promedio: <valor>`.

## e08_serializacion_json_csv.py
Caso de uso: Convertir un JSON en un CSV.

Requisitos:
- Leer `data/persona.json` (con claves `id` y `nombre`).
- Crear `data/persona.csv` con cabecera `id,nombre` y una fila con esos valores.

Salida esperada:
- Archivo CSV creado y (opcional) un mensaje de confirmación por consola.

## e09_regex_extract.py
Caso de uso: Extraer correos electrónicos con expresiones regulares.

Requisitos:
- Dado un texto, extraer los **correos válidos** con un patrón básico.
- Guardarlos en `data/emails.txt`, **uno por línea** (puedes evitar duplicados).

Salida esperada:
- Archivo `emails.txt` con los correos hallados.

## e10_excepciones_personalizadas.py
Caso de uso: Validar datos con excepciones personalizadas.

Requisitos:
- Define `DatoInvalido(Exception)`.
- Implementa `validar_edad(x)`:
  - Lanza `DatoInvalido` si `x` **no es entero** o si está fuera del rango **0..120**.
- Muestra una demostración usando `try/except`.

Salida esperada:
- Mensajes de validación que confirmen el comportamiento ante entradas válidas e inválidas.
