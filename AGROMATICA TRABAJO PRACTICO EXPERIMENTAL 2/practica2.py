import pandas as pd
import psycopg2
import matplotlib.pyplot as plt

# =========================================
# LEER ARCHIVO CSV
# =========================================

df_csv = pd.read_csv("datos_guayas.csv")

print("Datos leídos desde el CSV:")
print(df_csv.head())

# =========================================
# CONEXIÓN A POSTGRESQL
# =========================================

conexion = psycopg2.connect(
    host="localhost",
    database="clima_agro",
    user="postgres",
    password="TU_PASSWORD"
)

cursor = conexion.cursor()

# =========================================
# INSERTAR DATOS EN LA TABLA
# =========================================

for index, fila in df_csv.iterrows():

    anio = int(fila['YEAR'])
    dia = int(fila['DOY'])
    temperatura = float(fila['T2M'])
    humedad = float(fila['RH2M'])

    consulta = """
    INSERT INTO lecturas
    (anio, dia_del_anio, temperatura, humedad)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(consulta, (anio, dia, temperatura, humedad))

# Guardar cambios
conexion.commit()

print("\nDatos insertados correctamente en PostgreSQL")

# =========================================
# LEER DATOS DESDE POSTGRESQL
# =========================================

consulta_sql = "SELECT * FROM lecturas"

df = pd.read_sql(consulta_sql, conexion)

# =========================================
# MOSTRAR PRIMEROS REGISTROS
# =========================================

print("\nPrimeros registros:")
print(df.head())

# =========================================
# MOSTRAR ESTADÍSTICAS
# =========================================

print("\nEstadísticas:")
print(df.describe())

# =========================================
# CREAR GRÁFICO DE LÍNEAS
# =========================================

plt.figure(figsize=(10,5))

plt.plot(
    df['dia_del_anio'],
    df['temperatura'],
    marker='o',
    label='Temperatura'
)

plt.plot(
    df['dia_del_anio'],
    df['humedad'],
    marker='o',
    label='Humedad'
)

# Títulos
plt.title("Temperatura y Humedad")
plt.xlabel("Día del Año")
plt.ylabel("Valores")

# Mostrar leyenda
plt.legend()

# Cuadrícula
plt.grid(True)

# Mostrar gráfico
plt.show()

# =========================================
# CERRAR CONEXIÓN
# =========================================

cursor.close()
conexion.close()