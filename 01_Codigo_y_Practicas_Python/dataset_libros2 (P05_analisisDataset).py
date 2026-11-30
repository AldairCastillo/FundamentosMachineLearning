import pandas as pandita
import numpy as np
import matplotlib.pyplot as plt

archivo = pandita.read_csv("dataset_100_libros.csv")
print(archivo)


columns = archivo.columns
print("\nColumnas del dataframe:")
print(columns)

print("\nDatos de la columna numero_paginas: ")
df_paginas = archivo["numero_paginas"]
print(df_paginas)

print("\nNúmero de páginas que tiene el libro con menor páginas:")
print(min(df_paginas))

print("Número de páginas que tiene el libro con mayor páginas:")
print(max(df_paginas))

print("Promedio de páginas de los libros:")
print(np.mean(df_paginas))

print("Desviación estándar de las páginas:")
print(np.std(df_paginas))

print("\n variables numericas procesadas: ")
colums = ["numero_paginas", "calificacion_promedio", "precio_mxn"]

print("Métricas estadísticas: ")
for col in colums:
    print("Columna analizada: " + col)
    min_val = archivo[col].min()
    max_val = archivo[col].max()
    promedio = np.mean(archivo[col])
    desvstd = np.std(archivo[col])
    print("Min: " + str(min_val))
    print("Max: " + str(max_val))
    print("Promedio: " + str(promedio))
    print("Desvstd: " + str(desvstd))
    print()


    archivo.boxplot(column=col)
    plt.show()