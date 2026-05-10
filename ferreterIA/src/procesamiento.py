def limpiar_datos(df):
    df = df.dropna()

    df = df[df["Cantidad"] > 0]
    df = df[df["Precio_Unitario"] > 0]

    print("Datos limpios correctamente")
    return df