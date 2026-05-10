import pandas as pd

def cargar_datos(ruta):
    try:
        df = pd.read_excel(ruta)

        print("Datos cargados correctamente")
        print(df.head())

        print("\nInformación de los datos:")
        print(df.info())

        return df

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo en la ruta {ruta}")
    except Exception as e:
        print(f"Ocurrió un error: {e}")