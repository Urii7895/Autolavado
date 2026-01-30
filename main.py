"""
Módulo principal de la aplicación Autolavado.
Contiene la configuración de la API y las rutas principales.
"""

from typing import List
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException

from model import Usuario, Genero, Role

app = FastAPI()

db: List[Usuario] = [
    Usuario(
        id=uuid4(),
        primerNombre="Juan",
        apellidos="Perez",
        genero=Genero.MASCULINO,
        roles=[Role.ADMIN, Role.USER],
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Maria",
        apellidos="Gomez",
        genero=Genero.FEMENINO,
        roles=[Role.USER],
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Alex",
        apellidos="Lopez",
        genero=Genero.OTRO,
        roles=[Role.USER],
    ),
]


@app.get("/")
async def root():
    """Endpoint raíz que devuelve un mensaje de bienvenida."""
    return {"message": "Hola, bienvenido a la API de Autolavado."}


@app.get("/api/v1/users", response_model=List[Usuario])
async def get_users():
    """Obtiene la lista completa de usuarios."""
    return db


@app.get("/api/v1/users/{user_id}", response_model=Usuario)
async def get_user(user_id: UUID):
    """Busca un usuario por su ID."""
    for user in db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@app.put("/api/v1/users/{user_id}", response_model=Usuario)
async def update_user(user_id: UUID, usuario_actualizado: Usuario):
    """Actualiza la información de un usuario existente."""
    for index, user in enumerate(db):
        if user.id == user_id:
            usuario_actualizado.id = user_id
            db[index] = usuario_actualizado
            return db[index]
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: UUID):
    """Elimina un usuario por su ID."""
    for index, user in enumerate(db):
        if user.id == user_id:
            db.pop(index)
            return {"message": "Usuario eliminado correctamente"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")
