# 1) Definir la excepción personalizada
class DatoInvalido(Exception):
    """Excepción base para errores de validación de datos."""
    pass

# 2) Implementar la función de validación
def validar_edad(x):
    """
    Valida si x es un entero y está en el rango 0..120.
    Lanza DatoInvalido si no lo es.
    """
    if not isinstance(x, int):
        raise DatoInvalido(f"La edad debe ser un entero, no '{type(x).__name__}'.")
    
    if not (0 <= x <= 120):
        raise DatoInvalido(f"La edad ({x}) debe estar en el rango 0..120.")
    
    # Si pasa todas las validaciones
    return True

# 3) Demostración
entradas_prueba = [25, -5, 121, "veinte", 0, 120, 50.5]

print("--- Demostración de validar_edad ---")
for edad in entradas_prueba:
    try:
        if validar_edad(edad):
            print(f"✅ Edad Válida: {edad}")
    except DatoInvalido as e:
        print(f"Edad Inválida ({edad}): {e}")