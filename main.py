from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from database import engine, Base
from middleware import logging_middleware

# TODO 1: Importa los dos routers del lab:
#   from routers_auth import router as auth_router
#   from routers_productos import router as productos_router
# (Descomenta cuando hayas implementado los routers)
from routers_auth import router  as auth_router
from routers_productos import router as productos_router


# ─── Crear tablas ──────────────────────────────────────────────────────────
# create_all() crea las tablas si no existen — no borra datos existentes.
# En producción esto se reemplaza por migraciones con Alembic.
Base.metadata.create_all(bind=engine)


# ─── App ───────────────────────────────────────────────────────────────────
app = FastAPI(
    title="Lab Módulo 3 — Seguridad y JWT",
    description="API de práctica: autenticación, roles y CRUD de productos.",
    version="1.0.0",
)


# ─── Middlewares ───────────────────────────────────────────────────────────

# TODO 2: Registra el middleware de logging.
# Hint: app.add_middleware recibe una clase, pero logging_middleware es
# una función async. Para funciones usa este patrón:
#   from starlette.middleware.base import BaseHTTPMiddleware
#   app.add_middleware(BaseHTTPMiddleware, dispatch=logging_middleware)


# TODO 3: Añade CORSMiddleware con:
#   allow_origins=["http://localhost:3000", "http://localhost:5173"]
#   allow_credentials=True
#   allow_methods=["*"]
#   allow_headers=["*"]


# Compresión GZip para respuestas grandes (ya está resuelto)
app.add_middleware(GZipMiddleware, minimum_size=1000)


# ─── Routers ───────────────────────────────────────────────────────────────

app.include_router(auth_router)
app.include_router(productos_router)


# TODO 4: Registra los routers:
#   app.include_router(auth_router)
#   app.include_router(productos_router)
# (Descomenta cuando hayas importado los routers en TODO 1)


# ─── Health check ──────────────────────────────────────────────────────────

@app.get("/health", tags=["Sistema"])
def health_check():
    """Endpoint de comprobación rápida — sin autenticación."""
    return {"status": "ok", "modulo": "3 — Seguridad y JWT"}


# ─────────────────────────────────────────────────────────────────────────────
# EJECUTAR: uvicorn main:app --reload
# DOCS:     http://127.0.0.1:8000/docs
# HEALTH:   http://127.0.0.1:8000/health
# ─────────────────────────────────────────────────────────────────────────────
