from pathlib import Path
import pandas as pd

archivo_excel = Path(r"C:\Users\mrivas\Desktop\111\Usuarios para dar de baja.xlsx")

if not archivo_excel.exists():
    raise FileNotFoundError(f"No se encontró el archivo: {archivo_excel}")

carpeta_salida = archivo_excel.parent

with pd.ExcelFile(archivo_excel) as excel:
    for nombre_pestana in excel.sheet_names:
        datos = excel.parse(sheet_name=nombre_pestana)

        ruta_csv = carpeta_salida / f"{nombre_pestana}.csv"
        datos.to_csv(
            ruta_csv,
            sep=";",
            index=False,
            encoding="utf-8-sig",
        )

        print(f"Creado: {ruta_csv}")