import numpy as np

# Datos de sensores: 5 sensores, 7 días de mediciones
# Cada fila es un sensor, cada columna un día
np.random.seed(42)
temperaturas = np.random.uniform(15, 35, size=(5, 7))

forma = temperaturas.shape
print(forma)
media = np.mean(temperaturas)
print(media)
maxima = np.max(temperaturas)
print(maxima)
minima = np.min(temperaturas)
print(minima)
media_dia = np.mean(temperaturas, axis=0)
print(media_dia)
media_sensor = np.mean(temperaturas, axis=1)
print(media_sensor)
max_media_sensor = np.max(media_sensor)
print(max_media_sensor)
