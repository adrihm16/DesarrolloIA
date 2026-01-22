from functools import reduce

# Ventas mensuales en euros (Enero a Diciembre)
ventas = [15000, 18000, 22000, 17000, 25000, 30000, 28000, 32000, 27000, 29000, 35000, 40000]

def totalVentas(ventas):
    return reduce(lambda x, y: x + y, ventas)

print(totalVentas(ventas))

def calcular_estadisticas(ventas):
    total = totalVentas(ventas)
    promedio = total / len(ventas)
    mes_peor = min(ventas)
    mes_mejor = max(ventas)
    return (total, promedio, mes_peor, mes_mejor)

print(calcular_estadisticas(ventas))

def mejores_Media(ventas):
    media = totalVentas(ventas) / len(ventas)
    return list(filter(lambda x: x > media, ventas))

print(mejores_Media(ventas))

incremento = list(map(lambda x: x * 1.15, ventas))
print(incremento)
mayor30000 = list(filter(lambda x: x > 30000, ventas))
print(mayor30000)