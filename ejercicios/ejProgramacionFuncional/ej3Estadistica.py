from functools import reduce
ventas = [150, 200, 175, 300, 250, 180, 220]
totalVentas = reduce(lambda acc, val: acc + val, ventas, 0)
print(totalVentas)
ventaMaxima = reduce(lambda acc, val: acc if acc > val else val, ventas)
print(ventaMaxima)
promedio = round((reduce(lambda acc, val: acc + val, ventas, 0)/len(ventas)), 2)
print(promedio)