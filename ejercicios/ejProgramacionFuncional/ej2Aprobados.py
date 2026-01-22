notas = [4.5, 7.0, 3.2, 8.5, 5.5, 9.0, 4.0, 6.5]
aprobados = list(filter(lambda x: x >= 5, notas))
print(aprobados)