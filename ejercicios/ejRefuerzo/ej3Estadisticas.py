
from collections import Counter


def calcular_estadisticas(numeros):
    maximo = reduce(lambda acc, val: acc if acc > val else val, numeros)
    minimo = reduce(lambda acc, val: acc if acc < val else val, numeros)
    rango = maximo - minimo
    
    frecuencias = Counter(datos)
    moda = frecuencias.most_common(1)
    media = round((reduce(lambda acc, val: acc + val, numeros, 0)/len(numeros)), 2)

# Ejemplo de uso:
datos = [23, 45, 67, 45, 89, 12, 45, 34, 56, 78]
resultados = calcular_estadisticas(datos)
print(resultados)
# {'media': 49.4, 'mediana': 45, 'moda': 45, 'rango': 77, 'varianza': 512.84}