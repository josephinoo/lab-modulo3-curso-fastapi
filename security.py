from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
from jose import JWTError, jwt
from fastapi import HTTPException, status

# ─── Configuración ─────────────────────────────────────────────────────────
# En producción, SECRET_KEY viene de una variable de entorno.
# Genera una segura con: python -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY = "super-clave-secreta-para-el-lab-cambiala-en-produccion"
ALGORITHM  = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Contexto de Passlib con bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ─────────────────────────────────────────────────────────────────────────────
# FUNCIONES DE HASHING
# ─────────────────────────────────────────────────────────────────────────────

def hash_password(password: str) -> str:
    """
    TODO: Convierte una contraseña en texto plano a un hash bcrypt.

    Pasos:
      1. Usa pwd_context.hash(password) para generar el hash.
      2. Devuelve el hash resultante.

    Ejemplo:
      hash_password("mipass123") → "$2b$12$eImiTXuWVxfM37..."
    """
    # TODO: implementa esta función
    pass


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    TODO: Verifica si una contraseña en texto plano coincide con un hash bcrypt.

    Pasos:
      1. Usa pwd_context.verify(plain_password, hashed_password).
      2. Devuelve True si coinciden, False si no.

    Nunca descifra el hash — compara matemáticamente.
    """
    # TODO: implementa esta función
    pass


# ─────────────────────────────────────────────────────────────────────────────
# FUNCIONES DE JWT
# ─────────────────────────────────────────────────────────────────────────────

def create_access_token(data: dict) -> str:
    """
    TODO: Genera un JWT firmado con los datos del usuario.

    Pasos:
      1. Copia el dict `data` para no modificar el original.
      2. Calcula la fecha de expiración:
           expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
      3. Añade "exp": expire al payload copiado.
      4. Firma y serializa con jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM).
      5. Devuelve el token (string).

    Ejemplo de data que recibirás:
      {"sub": "1", "email": "ana@mail.com", "rol": "usuario"}
    """
    # TODO: implementa esta función
    pass


def decode_access_token(token: str) -> dict:
    """
    TODO: Valida y decodifica un JWT. Lanza HTTPException 401 si es inválido.

    Pasos:
      1. Dentro de un try/except JWTError:
           payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
      2. Extrae "sub" del payload. Si no existe, lanza el 401.
      3. Devuelve el payload completo.
      4. En el except JWTError: lanza HTTPException 401 con:
           detail="Token inválido o expirado"
           headers={"WWW-Authenticate": "Bearer"}

    ¿Qué valida jwt.decode() automáticamente?
      - Que la firma coincide con SECRET_KEY
      - Que el token no ha expirado (campo "exp")
      - Que el formato del token es correcto
    """
    # TODO: implementa esta función
    pass
