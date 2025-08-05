# App/exceptions.py
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi import status, HTTPException
from App.logger import logger  # Si quieres registrar logs opcionalmente

async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"Error en {request.url}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail},
    )

