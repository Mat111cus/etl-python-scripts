import pandas as pd
from sqlalchemy import create_engine

# 1. Variables del servidor y base de datos (con comillas)
SERVIDOR = 'PSTGSQL002'
BASE_DATOS = 'MSTR_DW'

# Cadena de conexión usando Autenticación de Windows
cadena_conexion = f"mssql+pyodbc://@{SERVIDOR}/{BASE_DATOS}?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
engine = create_engine(cadena_conexion)

# 2. Extracción con tu consulta SQL
query = """
    SELECT POLIZA, ASEGURADO, IMP_TOTAL, ESTADO 
    FROM microst.cv_amca_202608 
    WHERE ESTADO = 'V'
"""

print("Conectando a SQL Server y trayendo datos...")
df = pd.read_sql(query, engine)

# 3. Transformación (Ejemplo: cálculo de IVA 21%)
df['IMP_CON_IVA'] = df['IMP_TOTAL'] * 1.21

# 4. Mostrar primeras filas en pantalla
print("--- Datos extraídos y transformados ---")
print(df.head())

# 5. Guardar resultado en un archivo Excel local
df.to_excel('polizas_vigentes.xlsx', index=False)
print("¡Proceso finalizado! Archivo 'polizas_vigentes.xlsx' generado.")