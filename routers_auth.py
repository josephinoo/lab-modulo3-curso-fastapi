from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import UserRegister, UserOut, TokenResponse
from security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Autenticación"])


# ─────────────────────────────────────────────────────────────────────────────
# REGISTRO
# ─────────────────────────────────────────────────────────────────────────────

@router.post("/register", response_model=UserOut, status_code=201)
def registrar_usuario(datos: UserRegister, db: Session = Depends(get_db)):
    """
    TODO: Registra un usuario nuevo en la base de datos.

    Pasos:
      1. Verifica que el email no esté registrado:
           db.query(User).filter(User.email == datos.email).first()
         Si ya existe → HTTPException 400, detail="Email ya registrado".

      2. Hashea la contraseña con hash_password(datos.password).

      3. Crea el objeto User con:
           nombre=datos.nombre, email=datos.email,
           password_hash=<el hash>, rol="usuario", activo=True

      4. Guarda en la BD: db.add(nuevo_user), db.commit(), db.refresh(nuevo_user).

      5. Devuelve nuevo_user (FastAPI filtra con UserOut → sin password_hash).
    """
    # TODO: implementa este endpoint
    pass


# ─────────────────────────────────────────────────────────────────────────────
# LOGIN
# ─────────────────────────────────────────────────────────────────────────────

@router.post("/token", response_model=TokenResponse)
def login(
    form: OAuth2PasswordRequestForm = Depends(),   # lee username+password del form
    db: Session = Depends(get_db)
):
    """
    TODO: Verifica las credenciales y devuelve un JWT.

    Pasos:
      1. Busca el usuario por email (form.username es el email):
           db.query(User).filter(User.email == form.username).first()

      2. Si no existe el usuario O el password no coincide → HTTPException 401.
         Para verificar el password usa: verify_password(form.password, user.password_hash)
         Headers: {"WWW-Authenticate": "Bearer"}

      3. Crea el token con create_access_token({
             "sub": str(user.id),
             "email": user.email,
             "rol": user.rol
         })

      4. Devuelve TokenResponse(access_token=token).
    """
    # TODO: implementa este endpoint
    pass


# ─────────────────────────────────────────────────────────────────────────────
# PERFIL PROPIO
# ─────────────────────────────────────────────────────────────────────────────

@router.get("/me", response_model=UserOut)
def mi_perfil(
    # TODO: inyecta el usuario actual usando get_current_user de dependencies.py
    # Hint: from dependencies import get_current_user
    #       usuario_actual: User = Depends(get_current_user)
):
    """
    TODO: Devuelve el perfil del usuario autenticado.

    Pasos:
      1. Importa y usa Depends(get_current_user) como parámetro.
      2. Devuelve el objeto usuario directamente
         (FastAPI lo serializa con UserOut).
    """
    # TODO: implementa este endpoint
    pass
