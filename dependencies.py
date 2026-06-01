from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import get_db
from models import User
from security import decode_access_token

# OAuth2PasswordBearer le dice a FastAPI y a Swagger de dónde viene el token.
# tokenUrl="/auth/token" → es la URL donde el cliente obtiene el token.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")


# ─────────────────────────────────────────────────────────────────────────────
# DEPENDENCIA BASE — cualquier usuario autenticado
# ─────────────────────────────────────────────────────────────────────────────

async def get_current_user(
    token: str = Depends(oauth2_scheme),   # extrae el Bearer token del header
    db: Session = Depends(get_db)
) -> User:
    """
    TODO: Valida el JWT y devuelve el usuario de la BD.

    Pasos:
      1. Llama decode_access_token(token) para obtener el payload.
         Si el token es inválido, decode_access_token ya lanza el 401.
      2. Extrae el user_id desde payload["sub"].
      3. Busca el usuario en la BD:
           user = db.query(User).filter(User.id == int(user_id)).first()
      4. Si el usuario no existe → HTTPException 401, detail="Usuario no encontrado".
      5. Si el usuario no está activo (user.activo == False) → HTTPException 403,
         detail="Cuenta desactivada".
      6. Devuelve el objeto user.
    """
    # TODO: implementa esta función
    pass


# ─────────────────────────────────────────────────────────────────────────────
# DEPENDENCIA DERIVADA — solo administradores
# ─────────────────────────────────────────────────────────────────────────────

async def require_admin(
    user: User = Depends(get_current_user)   # encadena la dep anterior
) -> User:
    """
    TODO: Verifica que el usuario tenga rol de administrador.

    Pasos:
      1. Comprueba user.rol != "admin".
      2. Si no es admin → HTTPException 403,
         detail="Se requiere rol de administrador".
      3. Si sí es admin → devuelve el user.

    Nota: esta función no toca la BD, solo comprueba el objeto User
    que ya trajo get_current_user.
    """
    # TODO: implementa esta función
    pass
