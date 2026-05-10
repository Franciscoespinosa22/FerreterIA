import matplotlib.pyplot as plt

from Datos import cargar_datos
from procesamiento import limpiar_datos
from model_ML import entrenar_modelo
from recomendacion import recomendar


# =========================================
# PRODUCTO MÁS VENDIDO
# =========================================
def producto_mas_vendido(df):

    top = (
        df.groupby("Producto")["Cantidad"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n📦 Producto más vendido:")
    print(top.head(1))


# =========================================
# CLIENTE MÁS TOP
# =========================================
def cliente_top(df):

    top = (
        df.groupby("Cliente")["Total"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n Cliente más top:")
    print(top.head(1))


# =========================================
# CATEGORÍA MÁS IMPORTANTE
# =========================================
def categoria_top(df):

    top = (
        df.groupby("Categoria")["Total"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n🏆 Categoría más importante:")
    print(top.head(1))


# =========================================
# GRÁFICA VENTAS POR PRODUCTO
# =========================================
def ventas_por_producto(df):

    resumen = (
        df.groupby("Producto")["Total"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n📊 Ventas por producto:")
    print(resumen)

    plt.figure(figsize=(10, 6))

    resumen.plot(kind="bar")

    plt.title("Ventas por Producto")

    plt.xlabel("Producto")
    plt.ylabel("Ventas Totales")

    plt.xticks(rotation=45)

    plt.show()


# =========================================
# GRÁFICA MEJORES CLIENTES
# =========================================
def mejores_clientes(df):

    resumen = (
        df.groupby("Cliente")["Total"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\n📊 Top 10 clientes:")
    print(resumen)

    plt.figure(figsize=(10, 6))

    resumen.plot(kind="bar")

    plt.title("Mejores Clientes")

    plt.xlabel("Clientes")
    plt.ylabel("Total Comprado")

    plt.xticks(rotation=45)

    plt.show()


# =========================================
# CLIENTES POTENCIALES
# =========================================
def clientes_potenciales(df):

    resumen = (
        df.groupby("Cliente")["Total"]
        .sum()
        .sort_values(ascending=False)
    )

    top3 = resumen.head(3)

    print("\n💡 Clientes potenciales:")
    print(top3)

    return top3.index.tolist()

