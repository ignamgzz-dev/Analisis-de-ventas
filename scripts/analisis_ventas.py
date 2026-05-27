import pandas as pd
import matplotlib.pyplot as plt

# Cargar datos de ventas
df = pd.read_csv('datos/ventas.csv')

# Análisis 1: Ventas totales
ventas_totales = (df['cantidad'] * df['precio']).sum()
print(f"Ventas totales: ${ventas_totales:,.2f}")

# Análisis 2: Producto más vendido
producto_mas_vendido = df.groupby('producto')['cantidad'].sum().idxmax()
cantidad_max = df.groupby('producto')['cantidad'].sum().max()
print(f"Producto más vendido: {producto_mas_vendido} ({cantidad_max} unidades)")

# Análisis 3: Ventas por producto
ventas_por_producto = df.groupby('producto').apply(lambda x: (x['cantidad'] * x['precio']).sum())
print("\nVentas por producto:")
print(ventas_por_producto)

# Gráfico: Ventas por producto
plt.figure(figsize=(10, 6))
ventas_por_producto.plot(kind='bar', color='steelblue')
plt.title('Ventas por Producto', fontsize=14, fontweight='bold')
plt.xlabel('Producto')
plt.ylabel('Ventas ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('resultados/grafico_ventas.png')
print("\nGráfico guardado en resultados/grafico_ventas.png")
