import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker('es_CO')  # Colombia
Faker.seed(42)
np.random.seed(42)
random.seed(42)

# Función para limpiar texto (sin tildes, ñ, etc.)
import unicodedata
def clean_text(text):
    text = unicodedata.normalize('NFKD', text).encode('ASCII', 'ignore').decode('ASCII')
    return text.replace("'", "").replace('"', "").replace(" ", "_")

# ====== 1️⃣ Generar CLIENTES ======
clientes = []
generos = ["M", "F"]

for i in range(1, 101):  # 100 clientes
    nombre = clean_text(fake.first_name() + " " + fake.last_name())
    ciudad = clean_text(fake.city())
    edad = random.randint(18, 65)
    genero = random.choice(generos)
    clientes.append([i, nombre, ciudad, edad, genero])

df_clientes = pd.DataFrame(clientes, columns=["cliente_id", "nombre_cliente", "ciudad", "edad", "genero"])

# ====== 2️⃣ Generar PRODUCTOS (Electronica) ======
productos_lista = [
    "Laptop", "Mouse", "Teclado", "Monitor", "Tablet",
    "Smartphone", "Smartwatch", "Disco_Duro", "USB", "Camara",
    "Impresora", "Router", "Auriculares", "Microfono", "Parlante",
    "Cargador", "Memoria_RAM", "Tarjeta_Grafica", "CPU", "Fuente_Poder"
]

productos = []
for i, p in enumerate(productos_lista, start=1):
    precio = random.randint(100000, 5000000)  # entre $100K y $5M COP
    costo = int(precio * random.uniform(0.6, 0.85))
    productos.append([i, p, precio, costo])

df_productos = pd.DataFrame(productos, columns=["producto_id", "nombre_producto", "precio", "costo"])

# ====== 3️⃣ Generar VENTAS ======
ventas = []
for i in range(1, 1001):  # 1000 ventas
    cliente_id = random.randint(1, 100)
    producto_id = random.randint(1, 20)
    cantidad = random.randint(1, 5)
    fecha = fake.date_between(start_date='-12m', end_date='today')
    ventas.append([i, cliente_id, producto_id, cantidad, fecha])

df_ventas = pd.DataFrame(ventas, columns=["venta_id", "cliente_id", "producto_id", "cantidad", "fecha"])

# ====== 4️⃣ UNIFICAR TODO EN UN SOLO CSV ======
df_full = df_ventas.merge(df_clientes, on="cliente_id").merge(df_productos, on="producto_id")
df_full.to_csv("ventas_electronica_colombia.csv", index=False)

print("✅ Archivo generado: ventas_electronica_colombia.csv")
print(df_full.head())
