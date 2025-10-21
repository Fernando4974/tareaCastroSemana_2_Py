s = "  Hola Mundo! Slicing y Limpieza  "

# 1) Últimos 4 caracteres
ultimos_4 = s[-4:]

# 2) Cadena invertida
invertida = s[::-1]

# 3) Cadena sin espacios a los extremos (strip)
sin_espacios_extremos = s.strip()

print(f"Cadena original: '{s}'")
print("-" * 30)
print(f"1) Últimos 4 caracteres: '{ultimos_4}'")
print(f"2) Cadena invertida: '{invertida}'")
print(f"3) Sin espacios extremos (strip): '{sin_espacios_extremos}'")