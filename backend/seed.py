import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

async def seed():
    client = AsyncIOMotorClient(MONGODB_URI)
    db = client.dragon_ball_db
    collection = db.personajes

    await collection.delete_many({})

    personajes = [
        {"nombre": "Goku", "raza": "Saiyan", "poder": 9000, "tecnica": "Kamehameha", "afiliacion": "Z Fighters", "imagen": "/images/dragonball/goku.jpg"},
        {"nombre": "Vegeta", "raza": "Saiyan", "poder": 8500, "tecnica": "Galick Gun", "afiliacion": "Z Fighters", "imagen": "/images/dragonball/vegeta.jpg"},
        {"nombre": "Gohan", "raza": "Saiyan/Humano", "poder": 7000, "tecnica": "Masenko", "afiliacion": "Z Fighters", "imagen": "/images/dragonball/gohan.jpg"},
        {"nombre": "Piccolo", "raza": "Namekiano", "poder": 6000, "tecnica": "Special Beam Cannon", "afiliacion": "Z Fighters", "imagen": "/images/dragonball/piccolo.jpg"},
        {"nombre": "Freezer", "raza": "Mutante", "poder": 8000, "tecnica": "Death Beam", "afiliacion": "Ejercito de Freezer", "imagen": "/images/dragonball/freezer.jpg"},
        {"nombre": "Cell", "raza": "Androide", "poder": 7500, "tecnica": "Solar Kamehameha", "afiliacion": "Ninguna", "imagen": "/images/dragonball/cell.jpg"},
        {"nombre": "Majin Buu", "raza": "Majin", "poder": 7800, "tecnica": "Candy Beam", "afiliacion": "Ninguna", "imagen": "/images/dragonball/majinbuu.jpg"},
        {"nombre": "Trunks", "raza": "Saiyan/Humano", "poder": 6500, "tecnica": "Burning Attack", "afiliacion": "Z Fighters", "imagen": "/images/dragonball/trunks.jpg"},
        {"nombre": "Krillin", "raza": "Humano", "poder": 5000, "tecnica": "Destructo Disc", "afiliacion": "Z Fighters", "imagen": "/images/dragonball/krillin.jpg"},
        {"nombre": "Beerus", "raza": "Dios", "poder": 10000, "tecnica": "Hakai", "afiliacion": "Gods of Destruction", "imagen": "/images/dragonball/beerus.jpg"}
    ]

    await collection.insert_many(personajes)
    print(f"✅ {len(personajes)} personajes insertados correctamente!")
    client.close()

asyncio.run(seed())