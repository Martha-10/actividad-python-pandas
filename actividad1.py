# actividad1.py
# SM4 - Actividad 1: Python básico, NumPy y Pandas
# Autor: [Tu Nombre]
# -----------------------------------------------

import numpy as np

print("=== Parte A1: Suma de precios por producto ===")

# Python básico
productos = [("manzana", 1200), ("banana", 800), ("pera", 1500)]
suma_total = sum(precio for _, precio in productos)
print("Python -> Suma total:", suma_total)

# Con NumPy
precios = np.array([1200, 800, 1500])
print("NumPy  -> Suma total:", precios.sum())


print("\n=== Parte A2: Promedio de notas por estudiante ===")

# Python básico
notas = {
    "Ana": [4.5, 3.8, 4.0],
    "Luis": [3.0, 3.5, 4.2],
    "Marta": [5.0, 4.8, 4.9]
}

print("Python -> Promedios:")
for estudiante, lista_notas in notas.items():
    promedio = sum(lista_notas) / len(lista_notas)
    print(f"  {estudiante}: {promedio:.2f}")

# Con NumPy
print("NumPy  -> Promedios:")
for estudiante, lista_notas in notas.items():
    arr = np.array(lista_notas)
    promedio = arr.mean()
    print(f"  {estudiante}: {promedio:.2f}")


print("\n=== Parte A3: Filtrar cantidades altas ===")

# Python básico
productos = ["balón", "raqueta", "camiseta", "zapatillas"]
cantidades = [5, 2, 10, 1]

resultado = {p: c for p, c in zip(productos, cantidades) if c > 3}
print("Python -> Filtrados:", resultado)

# Con NumPy
productos_np = np.array(["balón", "raqueta", "camiseta", "zapatillas"])
cantidades_np = np.array([5, 2, 10, 1])

mask = cantidades_np > 3
resultado_numpy = dict(zip(productos_np[mask], cantidades_np[mask]))
print("NumPy  -> Filtrados:", resultado_numpy)
