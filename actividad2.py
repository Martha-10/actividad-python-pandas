# actividad2.py
# SM4 - Actividad 1: Parte B - Cargar y explorar un dataset con Pandas
# Autor: Martha Garcia
# --------------------------------------------------------------

import pandas as pd

# === Parte B: Cargar y explorar un dataset con Pandas ===

# 1. Cargar el dataset
ruta = "dataset_tienda_deportes_Q4_2025.xlsx"  
df = pd.read_excel(ruta)

# 2. Mostrar primeras y últimas 5 filas
print("\n=== Primeras 5 filas ===")
print(df.head())

print("\n=== Últimas 5 filas ===")
print(df.tail())

# 3. Número de filas y columnas
print("\n=== Forma del DataFrame (filas, columnas) ===")
print(df.shape)

# 4. Nombres de las columnas y sus tipos de datos
print("\n=== Columnas ===")
print(df.columns)

print("\n=== Tipos de datos ===")
print(df.dtypes)

# 5. Valores nulos por columna
print("\n=== Valores nulos por columna ===")
print(df.isnull().sum())

# 6. Estadísticas descriptivas de columnas numéricas
print("\n=== Estadísticas descriptivas ===")
print(df.describe())

# 7. Filtrar registros (ejemplo: ventas mayores a 1 millón de pesos)
ventas_altas = df[df["Total_Venta"] > 1_000_000]

print("\n=== Ventas mayores a 1 millón ===")
print(ventas_altas.head())  # mostramos solo algunas filas para no saturar

