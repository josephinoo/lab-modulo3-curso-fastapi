from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# SCHEMAS DE AUTENTICACIÓN
# ─────────────────────────────────────────────────────────────────────────────

class TokenResponse(BaseModel):
    """Lo que devuelve el endpoint POST /auth/token."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Datos extraídos del JWT (uso interno)."""
    user_id: Optional[str] = None
    email:   Optional[str] = None
    rol:     Optional[str] = None


# ─────────────────────────────────────────────────────────────────────────────
# SCHEMAS DE USUARIO
# ─────────────────────────────────────────────────────────────────────────────

class UserRegister(BaseModel):
    """Lo que recibe el endpoint al REGISTRAR un usuario."""
    nombre:   str
    email:    EmailStr   # valida formato email automáticamente
    password: str        # texto plano — solo en entrada, nunca se devuelve


class UserOut(BaseModel):
    """Lo que devuelve la API al consultar un usuario. Sin password."""
    id:     int
    nombre: str
    email:  str
    rol:    str
    activo: bool

    class Config:
        from_attributes = True   # permite leer objetos SQLAlchemy


class UserUpdate(BaseModel):
    """Campos opcionales para actualizar el perfil. Todos con default None."""
    nombre: Optional[str]     = None
    email:  Optional[EmailStr] = None


# ─────────────────────────────────────────────────────────────────────────────
# SCHEMAS DE PRODUCTO
# ─────────────────────────────────────────────────────────────────────────────

class ProductoCreate(BaseModel):
    """Lo que recibe el endpoint al CREAR un producto."""
    nombre:      str
    descripcion: Optional[str]   = ""
    precio:      float
    stock:       Optional[int]   = 0


class ProductoPatch(BaseModel):
    """
    Actualización PARCIAL — todos los campos son Optional.
    Si el cliente solo envía {"precio": 99.9} solo cambia el precio.
    El resto de campos quedan intactos gracias a exclude_unset=True.
    """
    nombre:      Optional[str]   = None
    descripcion: Optional[str]   = None
    precio:      Optional[float] = None
    stock:       Optional[int]   = None
    activo:      Optional[bool]  = None


class ProductoOut(BaseModel):
    """Lo que devuelve la API al consultar un producto."""
    id:          int
    nombre:      str
    descripcion: str
    precio:      float
    stock:       int
    activo:      bool
    owner_id:    Optional[int] = None

    class Config:
        from_attributes = True