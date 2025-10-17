import pandas as pd
from sqlalchemy import create_engine

# ======================
# 1️⃣ CONFIGURAR CONEXIÓN
# ======================
db_config = {
    "usuario": "postgres",
    "password": "Qwe.123*",
    "host": "localhost",
    "puerto": "5432",
    "base_datos": "tienda_electronica"
}

connection_url = f"postgresql://{db_config['usuario']}:{db_config['password']}@" \
                 f"{db_config['host']}:{db_config['puerto']}/{db_config['base_datos']}"

engine = create_engine(connection_url)

# ======================
# 2️⃣ LEER CSV UNIFICADO
# ======================
df = pd.read_csv("ventas_electronica_colombia.csv")

# ======================
# 3️⃣ CARGAR TABLA CLIENTES
# ======================
df_clientes = df[["cliente_id", "nombre_cliente", "ciudad", "edad", "genero"]].drop_duplicates()
df_clientes.to_sql("clientes", engine, if_exists="append", index=False)
print("✅ Clientes cargados")

# ======================
# 4️⃣ CARGAR TABLA PRODUCTOS
# ======================
df_productos = df[["producto_id", "nombre_producto", "precio", "costo"]].drop_duplicates()
df_productos.to_sql("productos", engine, if_exists="append", index=False)
print("✅ Productos cargados")

# ======================
# 5️⃣ CARGAR TABLA VENTAS
# ======================
df_ventas = df[["venta_id", "cliente_id", "producto_id", "cantidad", "fecha"]]
df_ventas.to_sql("ventas", engine, if_exists="append", index=False)
print("✅ Ventas cargadas")

print("🎉 Todo cargado correctamente en PostgreSQL")
