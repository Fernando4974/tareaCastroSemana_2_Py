# 1) Lista: cuadrados de enteros pares entre 0 y 20 inclusive
cuadrados_pares = [n**2 for n in range(0, 21) if n % 2 == 0]

# 2) Set: primeras letras (en minúscula)
nombres = ['Ada', 'Linus', 'Guido', 'Python']
primeras_letras = {nombre[0].lower() for nombre in nombres}

# 3) Diccionario: {n: n**3} para n en 1..5
cubos = {n: n**3 for n in range(1, 6)}

print(f"Cuadrados Pares (Lista): {cuadrados_pares}")
print(f"Primeras Letras (Set): {primeras_letras}")
print(f"Cubos (Dict): {cubos}")