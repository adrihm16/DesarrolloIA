import re
from collections import Counter

def analizar_texto(texto):
    texto_limpio = texto.lower()

    palabras = re.findall(r'\b\w+\b', texto_limpio)
    
    palabras_longitud = [re.sub(r'[^\w]', '', p) for p in palabras]
    
    palabras_longitud = [p for p in palabras_longitud if p]

    num_palabras = len(palabras_longitud)

    palabras_ordenadas_por_longitud = sorted(
        palabras_longitud, 
        key=len, 
        reverse=True
    )
    
    palabra_mas_larga = palabras_ordenadas_por_longitud[0] if palabras_longitud else "N/A"
    
    top_3_largas = []
    vistas = set() 
    for palabra in palabras_ordenadas_por_longitud:
        if palabra not in vistas:
            top_3_largas.append(palabra)
            vistas.add(palabra)
            if len(top_3_largas) == 3:
                break
    
    top_3_largas_str = ", ".join(top_3_largas)

    contador_caracteres = Counter(texto_limpio)
    
    vocales = 'aeiouáéíóúü' 
    
    conteo_vocales = {v: contador_caracteres.get(v, 0) for v in vocales}
    
    vocales_salida = ", ".join(
        [f"{v}={conteo_vocales[v]}" for v in 'aeiou'] 
    )

    print(f"Número de palabras: {num_palabras}")
    print(f"Palabra más larga: {palabra_mas_larga} ({len(palabra_mas_larga)} caracteres)")
    print(f"Vocales: {vocales_salida}")
    print(f"Top 3 palabras más largas: {top_3_largas_str}")
    
texto_ejemplo = "Python es un lenguaje de programación increíble para ciencia de datos"
print("--- Analizando Texto de Ejemplo ---")
analizar_texto(texto_ejemplo)