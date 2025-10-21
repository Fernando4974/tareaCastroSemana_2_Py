def merge_dicts_sum(d1, d2):
    """
    Fusiona d1 y d2. Si una clave existe en ambos, suma los valores.
    Si existe solo en uno, conserva el valor.
    """
    out = d1.copy()  # Empezar con una copia de d1
    
    for key, value in d2.items():
        if key in out:
            # Clave repetida: sumar valores
            out[key] += value
        else:
            # Clave solo en d2: conservar valor
            out[key] = value
            
    return out

d1 = {'a': 1, 'b': 2, 'z': 10}
d2 = {'b': 3, 'c': 4, 'a': 5}
out = merge_dicts_sum(d1, d2)

print(f"d1: {d1}")
print(f"d2: {d2}")
print(f"Resultado fusionado (out): {out}")