from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import NearestNeighbors

def entrenar_modelo(df):
    print("\n modelo para ML")
    le=LabelEncoder()
    df["Producto"] = le.fit_transform(df["Producto"])
    matriz=df.pivot_table(index="Cliente", columns="Producto", values="Cantidad", fill_value=0)
    modelo=NearestNeighbors(metric="cosine", algorithm="brute")
    modelo.fit(matriz)
    print("modelo entrenado correctamente")
    return modelo, matriz, le
