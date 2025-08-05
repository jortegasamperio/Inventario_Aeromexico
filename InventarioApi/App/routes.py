from fastapi import APIRouter, Depends, HTTPException
from App import schemas, crud, database

router = APIRouter()

def get_cursor():
    cursor = database.get_cursor()
    try:
        yield cursor
    finally:
        cursor.close()

@router.post("/productos", response_model=schemas.ItemResponse, summary="Agrega productos de alimentos y Bebidas al inventario")
def create(item: schemas.ItemCreate, cursor = Depends(get_cursor)):
    producto = crud.create_product(cursor, item)
    if not producto:
        raise HTTPException(status_code=404, detail="No se pudo crear el producto")    
    return producto

@router.get("/productos", response_model=list[schemas.ItemResponse], summary="Obtiene todos los productos de Alimentos y Bebidas del inventario")
def read_all(cursor = Depends(get_cursor)):
    producto = crud.get_products(cursor)
    if not producto:
        raise HTTPException(status_code=404, detail="No se encontraron productos")
    return producto

@router.get("/productos/{id}", response_model=schemas.ItemResponse, summary="Obtiene un producto de Alimentos y Bebidas del inventario por su clave Id")
def read(id: int, cursor = Depends(get_cursor)):
    producto = crud.get_product(cursor, id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@router.put("/productos/{id}", response_model=schemas.ItemResponse, summary="Actualiza un producto de Alimentos y Bebidas del inventario por su clave Id")
def update(id: int, item: schemas.ItemUpdate, cursor = Depends(get_cursor)):
    producto_actualizado = crud.update_product(cursor, id, item)
    if producto_actualizado is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")    
    return producto_actualizado

@router.delete("/productos/{id}", summary="Elimina un producto de Alimentos y Bebidas del inventario por su clave Id")
def delete(id: int, cursor = Depends(get_cursor)):
    producto_eliminado = crud.delete_product(cursor, id)
    if producto_eliminado is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")      
    return producto_eliminado
