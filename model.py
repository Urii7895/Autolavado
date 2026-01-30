"""
Modelos de datos para la aplicación Autolavado.
Define los esquemas y enumeraciones utilizados en la API.
"""

from enum import Enum
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel


class Genero(str, Enum):
    """Enumeración que representa el género del usuario."""

    MASCULINO = "Hombre"
    FEMENINO = "Mujer"
    OTRO = "Otro"


class Role(str, Enum):
    """Enumeración que representa los roles disponibles para un usuario."""

    ADMIN = "Admin"
    USER = "User"


class Usuario(BaseModel):
    """Modelo que representa un usuario dentro del sistema."""

    id: Optional[UUID] = None
    primerNombre: str
    apellidos: str
    genero: Genero
    roles: List[Role]
