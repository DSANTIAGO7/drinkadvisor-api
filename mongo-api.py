import os
from datetime import datetime, timezone

from fastapi import Body, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient

# ---------------------------------------------------------------
# Conexion a MongoDB Atlas
# La URI se configura como variable de entorno MONGO_URI en Render
# ---------------------------------------------------------------
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.environ.get("DB_NAME", "drinkadvisor")

client = MongoClient(MONGO_URI, tz_aware=True)
db = client[DB_NAME]

app = FastAPI(title="DrinkAdvisor - API de comentarios y eventos")

# CORS: permite que la aplicacion APEX (otro dominio) llame a esta API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def serializar(doc):
    """Convierte el ObjectId de Mongo a texto para poder devolverlo como JSON."""
    doc["_id"] = str(doc["_id"])
    return doc


@app.get("/")
def raiz():
    return {"mensaje": "API DrinkAdvisor funcionando"}


# ---------------------------------------------------------------
# COMENTARIOS
# ---------------------------------------------------------------
@app.get("/bares/{bar_id}/comentarios")
def obtener_comentarios(bar_id: int):
    # Punto 3: todos los comentarios del bar (filtro por bar_id)
    comentarios = db["comentarios_bares"].find({"bar_id": bar_id}).sort("date", -1)
    return [serializar(c) for c in comentarios]


@app.post("/bares/{bar_id}/comentarios")
def crear_comentario(bar_id: int, datos: dict = Body(...)):
    datos.pop("_id", None)
    datos["bar_id"] = bar_id
    datos["date"] = datetime.now(timezone.utc)

    # Punto 4: calificacion opcional, entero de 1 a 5
    if "calificacion" in datos:
        cal = datos["calificacion"]
        if not isinstance(cal, int) or isinstance(cal, bool) or not 1 <= cal <= 5:
            raise HTTPException(status_code=400, detail="calificacion debe ser un entero de 1 a 5")

    resultado = db["comentarios_bares"].insert_one(datos)
    return {"id": str(resultado.inserted_id), "mensaje": "Comentario creado"}


# ---------------------------------------------------------------
# EVENTOS
# ---------------------------------------------------------------
@app.get("/bares/{bar_id}/eventos")
def obtener_eventos(bar_id: int):
    # Punto 5: todos los eventos del bar
    eventos = db["eventos"].find({"bar_id": bar_id}).sort("fecha_creacion", -1)
    return [serializar(e) for e in eventos]


@app.post("/bares/{bar_id}/eventos")
def crear_evento(bar_id: int, datos: dict = Body(...)):
    # Punto 6: recibe el evento (estructura libre), agrega bar_id y fecha_creacion
    if not str(datos.get("nombre", "")).strip():
        raise HTTPException(status_code=400, detail="El campo nombre es obligatorio")

    datos.pop("_id", None)
    datos["bar_id"] = bar_id
    datos["fecha_creacion"] = datetime.now(timezone.utc)

    resultado = db["eventos"].insert_one(datos)
    return {"id": str(resultado.inserted_id), "mensaje": "Evento creado"}
