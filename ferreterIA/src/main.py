from Datos import cargar_datos
from procesamiento import limpiar_datos

from analisis import (
    producto_mas_vendido,
    cliente_top,
    categoria_top,
    ventas_por_producto,
    mejores_clientes,
    clientes_potenciales
)

from model_ML import entrenar_modelo
from recomendacion import recomendar


print("🚀 Iniciando sistema...")


# =====================================
# 1. CARGAR DATOS
# =====================================
df = cargar_datos("data/ventas.xlsx")


# =====================================
# 2. LIMPIAR DATOS
# =====================================
df = limpiar_datos(df)


# =====================================
# 3. KPIs
# =====================================
producto_mas_vendido(df)

cliente_top(df)

categoria_top(df)


# =====================================
# 4. GRÁFICAS
# =====================================
ventas_por_producto(df)

mejores_clientes(df)


# =====================================
# 5. MACHINE LEARNING
# =====================================
modelo, matriz, le = entrenar_modelo(df)


# =====================================
# 6. CLIENTES POTENCIALES
# =====================================
clientes = clientes_potenciales(df)


# =====================================
# 7. RECOMENDACIONES
# =====================================
print("\n🎯 Recomendaciones:")

for cliente in clientes:

    recomendacion = recomendar(
        cliente,
        modelo,
        matriz,
        le
    )

    print(cliente, "→", recomendacion)