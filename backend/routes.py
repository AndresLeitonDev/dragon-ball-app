from fastapi import APIRouter, HTTPException
from database import collection
from models import Personaje
from bson import ObjectId

router = APIRouter()

def personaje_serializer(personaje) -> dict:
    return {
        "id": str(personaje["_id"]),
        "nombre": personaje["nombre"],
        "raza": personaje["raza"],
        "poder": personaje["poder"],
        "tecnica": personaje["tecnica"],
        "afiliacion": personaje["afiliacion"],
        "imagen": personaje.get("imagen", "")
    }

@router.get("/", summary="Obtener todos los personajes de Dragon Ball")
async def obtener_todos():
    personajes = []
    async for personaje in collection.find():
        personajes.append(personaje_serializer(personaje))
    return personajes

@router.get("/{nombre}", summary="Obtener personaje por nombre")
async def obtener_por_nombre(nombre: str):
    personaje = await collection.find_one(
        {"nombre": {"$regex": nombre, "$options": "i"}}
    )
    if not personaje:
        raise HTTPException(status_code=404, detail="Personaje no encontrado")
    return personaje_serializer(personaje)

@router.post("/", summary="Crear un nuevo personaje")
async def crear_personaje(personaje: Personaje):
    resultado = await collection.insert_one(personaje.dict())
    nuevo = await collection.find_one({"_id": resultado.inserted_id})
    return personaje_serializer(nuevo)