unidad = input("Introduce La unidad (C), (F) o (K)")
temperatura = int(input("Introduce la temperatura"))
temperaturaC = 0
temperaturaF = 0
temperaturaK = 0
if unidad.lower() == "C".lower():
    temperaturaC = temperatura
    temperaturaF = (temperatura * 9 / 5) + 32
    temperaturaK = temperatura + 273.15
    pass
elif unidad.lower() == "F".lower():
    temperaturaC = (temperatura - 32) * 5 / 9
    temperaturaF = temperatura
    temperaturaK = temperaturaC + 273.15
    pass
else:
    temperaturaC = temperatura - 273.15
    temperaturaF = (temperaturaC * 9 / 5) + 32
    temperaturaK = temperatura
    pass
print("Temperatura Cº: ", temperaturaC)
print("temperatura Fº: ", temperaturaF)
print("temperatura Kº: ", temperaturaK)
