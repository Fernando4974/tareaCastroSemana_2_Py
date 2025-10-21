import re
from pathlib import Path

TEXTO = """
Contacto: info@empresa.com o soporte-dev@servidor.net.
Mi correo personal (inválido): micorreo@.com.ar
El correo de pruebas es test1234@dominio-sub.co.
Otro correo: user@local.net.
Este no es correo: @solo-arroba.com y hola@.
"""

# Patrón básico para correos:
# [caracteres]+ @ [caracteres]+ . [caracteres]+
# Adaptado para capturar correos simples: \b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b
PATRON_EMAIL = r'\b[\w\.-]+@[\w\.-]+\.\w{2,}\b'

# Extraer todos los correos
correos_hallados = re.findall(PATRON_EMAIL, TEXTO)

# Eliminar duplicados y asegurar uno por línea
correos_unicos = sorted(list(set(correos_hallados)))
output_content = "\n".join(correos_unicos)

# Guardar en data/emails.txt
OUTPUT_PATH = Path("data/emails.txt")
OUTPUT_PATH.parent.mkdir(exist_ok=True)
OUTPUT_PATH.write_text(output_content, encoding='utf-8')

print(f"Correos encontrados y guardados ({len(correos_unicos)} únicos) en: {OUTPUT_PATH.resolve()}")
print("-" * 30)
print("Contenido de emails.txt:")
print(output_content)