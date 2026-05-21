from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import router
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="Dragon Ball API",
    description="API REST de personajes de Dragon Ball con Python y MongoDB",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/personajes", tags=["Personajes"])

@app.get("/")
async def root():
    return {
        "message": "Dragon Ball API funcionando!",
        "endpoints": {
            "todos": "/api/personajes",
            "uno": "/api/personajes/{nombre}",
            "docs": "/docs"
        }
    }