from collections import Counter
from pathlib import Path
import re

from docx import Document

# Programa para contar palabras en archivos .txt y .docx
archivo = input("Ingrese la ruta del archivo (.txt o .docx): ").strip()
ruta = Path(archivo)
print(ruta)

if not ruta.exists():
    print("El archivo especificado no existe.")
    raise SystemExit(1)

try:
    if ruta.suffix.lower() == ".txt":
        texto = ruta.read_text(encoding="utf-8")
    elif ruta.suffix.lower() == ".docx":
        doc = Document(str(ruta))
        texto = "\n".join(parrafo.text for parrafo in doc.paragraphs)
    else:
        print("Formato no soportado. Usa un archivo .txt o .docx.")
        raise SystemExit(1)
except Exception as e:
    print(f"No se pudo leer el archivo: {e}")
    raise SystemExit(1)

# Regex: solo letras (incluye acentos/diacriticos), sin numeros ni puntuacion.
# Conserva mayusculas/minusculas para entregar palabras "crudas".
palabras_crudas = re.findall(r"[^\W\d_]+", texto, flags=re.UNICODE)

total_palabras = len(palabras_crudas)
print(f"Total palabras: {total_palabras}")

contador = Counter(palabras_crudas)
top_10 = contador.most_common(10)

print("\nLas 10 palabras mas frecuentes:")
for palabra, conteo in top_10:
    print(f"{palabra}: {conteo}")