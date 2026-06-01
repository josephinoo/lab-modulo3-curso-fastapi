from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import Response
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from models import Producto, User
from schemas import ProductoCreate, ProductoPatch, ProductoOut
from dependencies import get_current_user, require_admin

router = APIRouter(prefix="/productos", tags=["Productos"])


# ─────────────────────────────────────────────────────────────────────────────
# GET / — Listar  (PÚBLICO)
# ─────────────────────────────────────────────────────────────────────────────

@router.get("/", response_model=list[ProductoOut])
def listar_productos(
    skip: int = 0,
    limit: int = 10,
    activo: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    """Lista productos con paginación y filtro opcional por estado."""
    query = db.query(Producto)
    if activo is not None:
        query = query.filter(Producto.activo == activo)
    return query.offset(skip).limit(limit).all()


# ─────────────────────────────────────────────────────────────────────────────
# GET /{id} — Obtener uno  (PÚBLICO)
# ─────────────────────────────────────────────────────────────────────────────

@router.get("/{producto_id}", response_model=ProductoOut)
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    """Devuelve un producto por su ID. 404 si no existe."""
    producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado",
        )
    return producto


# ─────────────────────────────────────────────────────────────────────────────
# POST / — Crear  (REQUIERE AUTH)
# ─────────────────────────────────────────────────────────────────────────────

@router.post("/", response_model=ProductoOut, status_code=201)
def crear_producto(
    datos: ProductoCreate,
    db: Session = Depends(get_db),
    usuario_actual: User = Depends(get_current_user),
):
    """Crea un producto asociado al usuario autenticado."""
    producto = Producto(
        nombre=datos.nombre,
        descripcion=datos.descripcion or "",
        precio=datos.precio,
        stock=datos.stock or 0,
        activo=True,
        owner_id=usuario_actual.id,   # vincula al creador
    )
    db.add(producto)
    db.commit()
    db.refresh(producto)
    return producto


# ─────────────────────────────────────────────────────────────────────────────
# PATCH /{id} — Actualización parcial  (DUEÑO O ADMIN)
# ─────────────────────────────────────────────────────────────────────────────

@router.patch("/{producto_id}", response_model=ProductoOut)
def actualizar_producto(
    producto_id: int,
    datos: ProductoPatch,
    db: Session = Depends(get_db),
    usuario_actual: User = Depends(get_current_user),
):
    """Actualiza solo los campos enviados. Solo el dueño o un admin puede hacerlo."""
    producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    # Verificar permiso: debe ser el dueño o un admin
    if producto.owner_id != usuario_actual.id and usuario_actual.rol != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permiso para modificar este producto",
        )

    # exclude_unset=True → solo los campos que el cliente realmente envió
    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(producto, campo, valor)

    db.commit()
    db.refresh(producto)
    return producto


# ─────────────────────────────────────────────────────────────────────────────
# DELETE /{id} — Eliminar  (DUEÑO O ADMIN)
# ─────────────────────────────────────────────────────────────────────────────

@router.delete("/{producto_id}", status_code=204)
def eliminar_producto(
    producto_id: int,
    db: Session = Depends(get_db),
    usuario_actual: User = Depends(get_current_user),
):
    """Elimina un producto. Solo el dueño o un admin puede hacerlo."""
    producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    if producto.owner_id != usuario_actual.id and usuario_actual.rol != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permiso para eliminar este producto",
        )

    db.delete(producto)
    db.commit()
    return Response(status_code=204)


# ─────────────────────────────────────────────────────────────────────────────
# GET /admin/todos — Ver todos incluso inactivos  (SOLO ADMIN)
# ─────────────────────────────────────────────────────────────────────────────

@router.get("/admin/todos", response_model=list[ProductoOut])
def admin_listar_todos(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    """Devuelve TODOS los productos (activos e inactivos). Solo admins."""
    return db.query(Producto).all()
