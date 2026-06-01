from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base

class User(Base):
    __tablename__ = "users"
    id            = Column(Integer, primary_key=True, index=True)
    nombre        = Column(String, nullable=False)
    email         = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    rol           = Column(String, default="usuario")   # "usuario" | "admin"
    activo        = Column(Boolean, default=True)
    creado_en     = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    productos     = relationship("Producto", back_populates="owner")

class Producto(Base):
    __tablename__ = "productos"
    id          = Column(Integer, primary_key=True, index=True)
    nombre      = Column(String, nullable=False)
    descripcion = Column(String, default="")
    precio      = Column(Float, nullable=False)
    stock       = Column(Integer, default=0)
    activo      = Column(Boolean, default=True)
    owner_id    = Column(Integer, ForeignKey("users.id"))
    owner       = relationship("User", back_populates="productos")
