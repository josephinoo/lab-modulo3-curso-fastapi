# Lab Módulo 3 — Seguridad, JWT y Middlewares

## Estructura de archivos

```
lab_modulo3/
├── README.md              ← Este archivo
├── requirements.txt       ← Dependencias
├── seed.py                ← Crea la BD y llena con datos falsos
├── database.py            ← Conexión a SQLite (ya resuelto)
├── models.py              ← Tablas User y Producto (ya resuelto)
├── schemas.py             ← TODO: Esquemas Pydantic de entrada/salida
├── security.py            ← TODO: hash_password, verify_password, JWT
├── dependencies.py        ← TODO: get_current_user, require_admin
├── routers_auth.py        ← TODO: /auth/register, /auth/token, /auth/me
├── routers_productos.py   ← TODO: CRUD completo de productos
├── middleware.py          ← TODO: logging_middleware
└── main.py                ← TODO: conectar todo
```

## Pasos para empezar

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Crear la BD y llenarla con datos falsos
python seed.py

# 3. Arrancar la app (una vez completes los TODO)
uvicorn main:app --reload

# 4. Abrir la documentación interactiva
open http://127.0.0.1:8000/docs
```

## Orden recomendado para completar los TODOs

1. `schemas.py`       — Define los esquemas Pydantic (sin lógica, solo tipos)
2. `security.py`      — Funciones de hash y JWT (Python puro, testeable)
3. `dependencies.py`  — get_current_user y require_admin con Depends()
4. `routers_auth.py`  — Register, login y /me
5. `routers_productos.py` — CRUD de productos con permisos
6. `middleware.py`    — Logging middleware
7. `main.py`          — Conectar todo, registrar routers y middlewares

## Credenciales de prueba (generadas por seed.py)

| Rol    | Email               | Password  |
|--------|---------------------|-----------|
| Admin  | admin@lab.com       | admin123  |
| User 1 | (ver output seed)   | pass1234  |
| User 2 | (ver output seed)   | pass2234  |

## Retos bonus

- [ ] Bonus 1: Endpoint `PATCH /auth/me` para actualizar nombre/email del propio perfil
- [ ] Bonus 2: Endpoint `GET /usuarios/` (solo admin) para listar todos los usuarios
- [ ] Bonus 3: Filtro `GET /productos/?owner_id=2` para ver productos de un usuario
- [ ] Bonus 4: Rate limiting — rechazar si un usuario hace más de 10 requests/minuto
