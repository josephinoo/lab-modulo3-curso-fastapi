import time
import logging
from fastapi import Request

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("lab_modulo3")


async def logging_middleware(request: Request, call_next):
    """
    TODO: Registra cada petición HTTP con su método, ruta, código y tiempo.

    Pasos:
      1. Guarda el tiempo de inicio: inicio = time.time()
      2. Llama al siguiente handler: response = await call_next(request)
         Esto ejecuta el endpoint (o el siguiente middleware).
      3. Calcula el tiempo en milisegundos:
           ms = (time.time() - inicio) * 1000
      4. Registra con logger.info():
           f"{request.method} {request.url.path} → {response.status_code} ({ms:.1f}ms)"
      5. Añade el tiempo como header en la respuesta:
           response.headers["X-Process-Time"] = f"{ms:.1f}ms"
      6. Devuelve la response.

    Output esperado en la terminal:
      10:32:45 | INFO | GET /productos/ → 200 (4.2ms)
      10:32:51 | INFO | POST /auth/token → 200 (82.1ms)
      10:32:58 | INFO | GET /productos/999 → 404 (2.8ms)
    """
    # TODO: implementa el middleware
    pass
