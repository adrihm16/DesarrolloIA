import numpy as np

ventas = np.array([
    [1000, 1200, 1100, 1300],
    [900, 1000, 950, 1050],
    [1500, 1600, 1550, 1700]
])

# a) shape
print(ventas.shape)

# b) Ventas Tienda 2
print(ventas[1])

# c) Ventas Trimestre 3
print(ventas[:, 2])

# d) Total por tienda (suma por filas)
print(ventas.sum(axis=1))

# e) Total por trimestre (suma por columnas)
print(ventas.sum(axis=0))

# f) Media por tienda
print(np.mean(ventas, axis=1))

# g) Tienda con mayores ventas
print(np.argmax(ventas))

# h) Trimestre con menores ventas
print(np.argmin(ventas))