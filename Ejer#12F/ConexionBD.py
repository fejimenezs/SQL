from sqlalchemy import create_engine

# 🗂 Parámetros de conexión (EDITA AQUÍ)
db_config = {
    "usuario": "postgres",     # <-- Cambia si usas otro usuario
    "password": "Qwe.123*",       # <-- Tu contraseña de PostgreSQL
    "host": "localhost",       # <-- O IP del servidor
    "puerto": "5432",          # <-- Puerto por defecto
    "base_datos": "tienda_electronica"  # <-- Nombre de tu BD
}

# 🔌 Crear cadena de conexión
connection_url = f"postgresql://{db_config['usuario']}:{db_config['password']}@" \
                 f"{db_config['host']}:{db_config['puerto']}/{db_config['base_datos']}"

# 🚀 Crear conexión
engine = create_engine(connection_url)

# 🧪 Probar conexión
try:
    with engine.connect() as connection:
        print("✅ Conexión a PostgreSQL exitosa")
except Exception as e:
    print("❌ Error de conexión:", e)

