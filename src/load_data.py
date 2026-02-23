import os
from pymongo import MongoClient, InsertOne
import pandas as pd
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()


# Conexión a MongoDB Atlas
client = MongoClient(os.getenv("MONGO_URI"))
print("Bases de datos disponibles:", client.list_database_names())

db = client["lab4_mflix"]
collection = db["movies_group04"]


# Ruta del CSV
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "../data/movies.csv")


# Leer CSV
df = pd.read_csv(csv_path)


# Convertir columnas numéricas 
numeric_columns = [
    "year",
    "runtime",
    "imdb.rating",
    "imdb.votes"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")


# Mantener nulos sin romper tipos
df = df.where(pd.notnull(df), None)


# Verificar tipos 
print("\nTipos de columnas:")
print(df.dtypes)


# Convertir a lista de diccionarios
data = df.to_dict(orient="records")


# Crear operaciones Bulk
operations = [InsertOne(doc) for doc in data]


# Limpiar colección antes
collection.delete_many({})


# Ejecutar Bulk Write
collection.bulk_write(operations)

print("\nDatos cargados correctamente con bulk_write")