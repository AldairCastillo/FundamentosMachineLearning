import random as rnd
import math
from matplotlib import pyplot as plt

rnd.seed(4)
X = []
Y = []
clase = []

ID = []                 #lista para la enumeración
contador_id = 1         #esto también

for i in range(0, 50, 1):
    ID.append(contador_id)
    X.append(rnd.randint(0, 10) * -1)
    Y.append(rnd.randint(0, 10))
    clase.append(0)
    contador_id += 1

for i in range(0, 50, 1):
    ID.append(contador_id)
    X.append(rnd.randint(0, 10))
    Y.append(rnd.randint(0, 10) * -1)
    clase.append(1)
    contador_id += 1

# ------------------------------------Se guarda en el csv----------------------------------------------------------
archivo = open("datos_ventas2.csv", "w")
archivo.write("ID,X,Y,Clase\n")
for i in range(len(X)):
    archivo.write(str(ID[i]) + "," + str(X[i]) + "," + str(Y[i]) + "," + str(clase[i]) + "\n")
archivo.close()


# ------------------------------------identificación de cual quieres---------------------------------------------------------
punto_ref_idx = 74    #cambiar aqui jejeje  (codigo id = 0  / excel = 1)
punto_prueba_x = X[punto_ref_idx]
punto_prueba_y = Y[punto_ref_idx]
clase_referencia = clase[punto_ref_idx]  



print(f"Punto de Referencia seleccionado: ID {ID[punto_ref_idx]} | Coordenadas ({punto_prueba_x}, {punto_prueba_y}) | Clase: {clase_referencia}")
resultados_distancia = []

for i in range(len(X)):
    # se ignora el calcular la distancia del punto consigomismo
    if i == punto_ref_idx:
        continue
        #Formula de distancia de dos putnos d = √((x2 - x1)² + (y2 - y1)²)
    distancia = math.sqrt((X[i] - punto_prueba_x)**2 + (Y[i] - punto_prueba_y)**2)
    
    resultados_distancia.append({
        "id": ID[i],
        "x": X[i],
        "y": Y[i],
        "distancia": distancia,
        "clase": clase[i]
    })


# ordena por distancia, pero si hay empate, verifica si la clase 
# es igual a la clase_referencia. Si es igual, le asigna un 0 (va primero), 
# si es diferente, le asigna un 1 (va después).
resultados_ordenados = sorted(
    resultados_distancia, 
    key=lambda k: (k['distancia'], 0 if k['clase'] == clase_referencia else 1)
)

# Imprimir la tabla ordenada 
print(f"{'ID':<4} | {'Distancia':<15} | {'Clase':<5} | {'Coordenada (X,Y)'}")
print("-" * 50)

for p in resultados_ordenados[:100]:
    # Si la clase es igual a la del punto, se señala
    marca = " <--" if p['clase'] == clase_referencia else ""
    print(f"{p['id']:<4} | {p['distancia']:<15.4f} | {p['clase']:<5} | ({p['x']}, {p['y']}){marca}")

# ------------------------------------grafica----------------------------------------------------------
plt.scatter(X, Y, c=clase, cmap='bwr', alpha=0.6, label="Datos Base")
plt.scatter(punto_prueba_x, punto_prueba_y, color='green', marker='X', s=100, label="Punto de Prueba")
plt.title("Gráfico con Punto a Clasificar (KNN)")
plt.legend()
plt.show()
