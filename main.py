import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#cargar datos de ventas
df = pd.read_csv("data/ventas.csv")

#Revisar datos
print("Dataset cargado correctamente")
print(df.head())

#Limpiar nulos
df.dropna(inplace=True)

#2. KPI básico
total_ingresos = df["ingresos_totales"].sum()
ventas_totales = df["cantidad"].sum()
ticket_promedio = df["ingresos_totales"].mean()

print(f"Ingresos Totales: {total_ingresos}")
print(f"Ventas Totales (cantidad): {ventas_totales}")
print(f"Ticket Promedio: {ticket_promedio:.2f}")

#3. Análisis de ventas por región
ventas_region = df.groupby("region")["ingresos_totales"].sum().reset_index()
print("\nVentas por Región:")
print(ventas_region)

#Gráfico de ventas por región
plt.figure(figsize=(8,5))
sns.barplot(data=ventas_region, x="region", y="ingresos_totales")
plt.title("Ingresos Totales por Región")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("ventas_por_region.png")
plt.show()

#4. Análisis de ventas por categoria
ventas_categoria = df.groupby("categoria")["ingresos_totales"].sum().reset_index()

plt.figure(figsize=(6,4))
sns.barplot(data=ventas_categoria, x="categoria", y="ingresos_totales")
plt.title("Ingresos Totales por Categoría")
plt.tight_layout()
plt.savefig("ventas_por_categoria.png")
plt.show()

#5. Tendencia temporal de ventas
df["fecha"] = pd.to_datetime(df["fecha"])
ventas_tiempo = df.groupby("fecha")["ingresos_totales"].sum().reset_index()

plt.figure(figsize=(10,5))
sns.lineplot(data=ventas_tiempo, x="fecha", y="ingresos_totales", markers="o")
plt.title("Tendencia de Ingresos en el Tiempo")
plt.tight_layout()
plt.savefig("tendencia_ventas.png")
plt.show()

#Crear columna de ingresos totales
#df["ingresos_totales"] = df["cantidad"] * df["precio_unitario"]
