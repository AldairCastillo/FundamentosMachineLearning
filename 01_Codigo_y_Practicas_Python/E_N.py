
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler


df = pd.read_csv('dataset_100_libros.csv')
print("Dataset_libros")
print(df.head())


columna1 = 'numero_paginas'
columna2 = 'anio_publicacion'
columna3 = 'calificacion_promedio'
columna4 = 'cantidad_evaluaciones'
columna5 = 'premios_ganados'
columna6 = 'precio_mxn'

columnas_numericas = [columna1, columna2, columna3, columna4, columna5, columna6]

escalador_estandar = StandardScaler()

df_estandarizado = df.copy()

df_estandarizado[columnas_numericas] = escalador_estandar.fit_transform(df[columnas_numericas])

escalador_minmax = MinMaxScaler()

df_normalizado = df.copy()

df_normalizado[columnas_numericas] = escalador_minmax.fit_transform(df[columnas_numericas])


print("\nEstandarización")
print(df_estandarizado[columnas_numericas].head())

print("\nNormalización")
print(df_normalizado[columnas_numericas].head())

df_estandarizado.to_excel('resultado_estandarizado.xlsx', index=False)
df_normalizado.to_excel('resultado_normalizado.xlsx', index=False)

print("\n¡Listo! :D ")