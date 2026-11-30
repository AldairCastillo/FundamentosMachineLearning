archivo = "metricas.csv"
with open(archivo, 'r', encoding='utf-8-sig') as f:
    lineas = f.readlines()

encabezados = lineas[0].strip().split(',')
nom_x = encabezados[0]
nom_y = encabezados[1]
x = []
y = []

for l in lineas[1:]:
    fila = l.strip().split(',')
    if len(fila) == 2:
        x.append(float(fila[0]))
        y.append(float(fila[1]))

n = len(x)

# Calculo de promedios
suma_x = 0
suma_y = 0
for i in range(n):
    suma_x += x[i]
    suma_y += y[i]

prom_x = suma_x / n
prom_y = suma_y / n

# Sacar la pendiente (m) y la interseccion (b)
arriba = 0
abajo = 0
for i in range(n):
    arriba += (x[i] - prom_x) * (y[i] - prom_y)
    abajo += (x[i] - prom_x) ** 2

m = arriba / abajo
b = prom_y - (m * prom_x)

# Calcular las predicciones
y_pred = []
for val in x:
    y_pred.append((m * val) + b)

# Variables para ir sumando los errores
mae_sum = 0
mse_sum = 0
mape_sum = 0

# Ciclo principal para las metricas
for i in range(n):
    error = y[i] - y_pred[i]
    mae_sum += abs(error)
    mse_sum += error ** 2
    mape_sum += abs(error / y[i])

mae = mae_sum / n
mse = mse_sum / n
rmse = mse ** 0.5
mape = (mape_sum / n) * 100


print(f"{nom_x:^12} | {nom_y:^12} | Predicción")

for i in range(n):
    print(f"{x[i]:^12} | {y[i]:^12} | {y_pred[i]:.4f}")

print("\n Metricas de error: ")
print(f"MAE:  {mae:.4f}")
print(f"MSE:  {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"MAPE: {mape:.4f}%")