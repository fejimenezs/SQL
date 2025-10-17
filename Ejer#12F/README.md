# 🛒 Análisis de Ventas y Clientes con PostgreSQL y Python

Este proyecto tiene como objetivo realizar un análisis de datos de una tienda, utilizando una base de datos en **PostgreSQL** y consultas desde **Python con SQLAlchemy**. El propósito principal es responder preguntas clave del negocio y calcular KPI relevantes como margen de venta, ticket promedio y crecimiento mensual.

---

## 🎯 Objetivos del Proyecto

- Conectar Python a PostgreSQL mediante SQLAlchemy.
- Consultar información de productos, clientes y ventas.
- Identificar productos más rentables.
- Analizar comportamiento de clientes por género y ciudad.
- Generar métricas de negocio (KPI):
  - 📌 Margen de venta
  - 📌 Ticket promedio
  - 📌 Clientes nuevos
  - 📌 Crecimiento mensual de ventas

---

## 🧪 Consultas Realizadas

1️⃣ **¿Qué producto tiene mayor margen de venta?**  
2️⃣ **¿Existen diferencias de consumo por género o ciudad?**  
3️⃣ **Ventas y clientes nuevos por mes (para gráficas).**  
4️⃣ **Ticket promedio.**  
5️⃣ **Crecimiento mensual de ventas.**

---

## 🛠 Tecnologías Utilizadas

| Herramienta | Uso |
|-------------|------------------------|
| Python      | Lógica y consultas SQL |
| SQLAlchemy  | Conexión y ORM         |
| PostgreSQL  | Base de datos          |
| Jupyter / VSCode | Ejecución y análisis |
| Pandas / Matplotlib | Visualización de datos |

---

## 🚀 Cómo Ejecutar el Proyecto

```bash
# 1️⃣ Instalar dependencias
pip install sqlalchemy psycopg2 pandas matplotlib

# 2️⃣ Ejecutar el archivo principal
python consultas_tienda.py
