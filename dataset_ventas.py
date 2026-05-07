import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

n = 100
productos = ['Laptop Dell', 'iPhone 14', 'Samsung TV', 'iPad Pro', 'MacBook Air', 
             'Monitor LG', 'Teclado Logitech', 'Mouse Microsoft', 'Auriculares Sony', 'Impresora HP']
categorias = ['Electrónica', 'Computación', 'Telefonía', 'Accesorios', 'Oficina']
vendedores = ['Carlos Ruiz', 'María López', 'Juan Pérez', 'Ana Martínez', 'Luis García']
regiones = ['Norte', 'Sur', 'Este', 'Oeste', 'Centro']
clientes_tipo = ['Individual', 'Empresa', 'Gobierno', 'Educación']
metodos_pago = ['Tarjeta', 'Transferencia', 'Efectivo', 'Crédito', 'PayPal']

fecha_inicio = datetime.now() - timedelta(days=365)
fechas = [fecha_inicio + timedelta(days=random.randint(0, 365)) for _ in range(n)]

df = pd.DataFrame({
    'id_venta': range(1, n+1),
    'fecha': [fecha.strftime('%Y-%m-%d') for fecha in fechas],
    'producto': [random.choice(productos) for _ in range(n)],
    'categoria': [random.choice(categorias) for _ in range(n)],
    'cantidad': [random.randint(1, 10) for _ in range(n)],
    'precio_unitario': [random.randint(100, 5000) for _ in range(n)],
    'costo': [random.randint(50, 3000) for _ in range(n)],
    'vendedor': [random.choice(vendedores) for _ in range(n)],
    'region': [random.choice(regiones) for _ in range(n)],
    'cliente_tipo': [random.choice(clientes_tipo) for _ in range(n)],
    'descuento': [round(random.uniform(0.0, 0.3), 2) for _ in range(n)],
    'metodo_pago': [random.choice(metodos_pago) for _ in range(n)]
})

# 1 vista del data
print("Dataset de ventas ")
print(df.head())

#2 Estructura del DataFrma 
print("n\ Estrctura")
print(df.describe())

#3  Estadistica desciptiva 
print ("n\ Estadistica decriptiva")
print(df.describe())

#4 Filtrado Simple (Mayor a 5 )
print("n\ Filtrado")
filtro_simple =df[df['cantidad'] > 5]
print(filtro_simple.head())

#5 Utilizacion de .loc
print("\n---  Uso de .loc ---")
print(df.loc[0:4, ['producto', 'precio_unitario']])

#6 Uso de .iloc (Filas 10 a 15, columnas 2 a 4)
print("\n--Uso de .iloc ---")
print(df.iloc[10:16, 2:5])

#7 Estadistica individual 
print("\n--- Métricas individuales ---")
print(f"Precio promedio: {df['precio_unitario'].mean()}")
print(f"Total productos vendidos: {df['cantidad'].sum()}")


