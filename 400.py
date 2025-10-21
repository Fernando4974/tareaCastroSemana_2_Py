def fabrica_contador():
    """
    Retorna una función 'inc' que actúa como un contador interno.
    Utiliza un closure y 'nonlocal'.
    """
    contador = 0
    
    def inc():
        nonlocal contador  # Permite modificar la variable 'contador' de la función externa
        contador += 1
        return contador
    
    return inc

# Demostración
contador1 = fabrica_contador()
contador2 = fabrica_contador() # Un segundo contador independiente

print(f"Llamada 1 (Contador 1): {contador1()}")
print(f"Llamada 2 (Contador 1): {contador1()}")
print(f"Llamada 1 (Contador 2 INDEPENDIENTE): {contador2()}")
print(f"Llamada 3 (Contador 1): {contador1()}")