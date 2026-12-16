import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DB = os.getenv("MONGODB_DB", "examen_articulos")

if not MONGODB_URI:
    raise RuntimeError(
        "Falta la variable de entorno MONGODB_URI (ver README.md)."
    )

client = MongoClient(MONGODB_URI, tz_aware=True)
db = client[MONGODB_DB]
articulos: Collection = db["articulos"]