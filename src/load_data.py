import os
from pymongo import MongoClient, InsertOne
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

#Conexión a Atlas
client = MongoClient(os.getenv("MONGO_URI"))
print(client.list_database_names())
db = client["lab4_mflix"]
collection = db["movies_group04"]

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "../data/movies.csv")
df = pd.read_csv(csv_path)

#Limpiar valores nulos
df = df.fillna("")

#Convertir a lista de diccionarios
data = df.to_dict(orient="records")

#Crear operaciones bulk
operations = [InsertOne(doc) for doc in data]

#Ejecutar bulk_write
collection.bulk_write(operations)

print("Datos cargados correctamente con bulk_write")