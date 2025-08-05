import pytest
from fastapi.testclient import TestClient
from App.main import app
from App.models import init_db

# Inicializar cliente
client = TestClient(app)

# Inicializar base de datos (asegúrate que usa H2 en memoria o equivalente)
init_db()

def test_create_product():
    response = client.post("/api/productos", json={
        "nombre": "Coca-Cola",
        "descripcion": "Bebida gaseosa",
        "estatus": True
    })

    assert response.status_code == 200
    data = response.json()

    # Validaciones del contenido
    assert data["nombre"] == "Coca-Cola"
    assert data["descripcion"] == "Bebida gaseosa"
    assert data["estatus"] is True
    assert "id" in data  # Asegúrate de que se devuelva un ID
