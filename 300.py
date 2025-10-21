def suma_avanzada(*args, factor=1, **kwargs):
    """
    Suma solo los valores numéricos de *args y multiplica el total por factor.
    Ignora **kwargs.
    """
    total = 0
    for item in args:
        # Sumar solo si es un tipo numérico (int o float)
        if isinstance(item, (int, float)):
            total += item
            
    return total * factor

# Ejemplo de uso
resultado1 = suma_avanzada(1, 2, 3, factor=2)
# Demostración con otros tipos de datos y kwargs
resultado2 = suma_avanzada(10, 'ignorar', 5.5, [1, 2], factor=3, nombre='test')

print(f"suma_avanzada(1, 2, 3, factor=2) -> {resultado1}")
print(f"suma_avanzada(10, 'ignorar', 5.5, [...], factor=3, ...) -> {resultado2}")