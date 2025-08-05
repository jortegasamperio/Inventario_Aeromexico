from fastapi import FastAPI, HTTPException
from App.routes import router
from App.models import init_db
from App.exceptions import http_exception_handler

app = FastAPI(
    title="Inventario Alimentos y Bebidas",
    version="1.0.0",
    description="Api REST para gestionar el inventario de alimentos y bebidas en Aeroméxico"
)

init_db()

app.include_router(router, prefix="/api")

app.add_exception_handler(HTTPException, http_exception_handler)

