import numpy as np

# Calificaciones: 20 estudiantes, 5 asignaturas
# Filas = estudiantes, Columnas = asignaturas
np.random.seed(123)
calificaciones = np.random.uniform(4, 10, size=(20, 5))
calificaciones = np.round(calificaciones, 1)

asignaturas = ["Matemáticas", "Física", "Programación", "Inglés", "Historia"]
