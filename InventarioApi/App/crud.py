from App.schemas import ItemCreate, ItemUpdate, ItemResponse
from App.logger import logger

def create_product(cursor, item: ItemCreate):
    cursor.execute(
        "INSERT INTO productos (nombre, descripcion, estatus) VALUES (?, ?, ?)",
        [item.nombre, item.descripcion, item.estatus]
    )
    cursor.execute("SELECT MAX(id) FROM productos")
    new_id = cursor.fetchone()[0]
    logger.info(f"Producto creado con ID: {new_id}")
    return ItemResponse(id=new_id, **item.dict())

def get_products(cursor):
    cursor.execute("SELECT id, nombre, descripcion, estatus FROM productos")
    rows = cursor.fetchall()
    logger.debug(f"Se encontraron {len(rows)} productos")
    return [ItemResponse(id=row[0], nombre=row[1], descripcion=row[2], estatus=row[3]) for row in rows]

def get_product(cursor, product_id: int):
    cursor.execute("SELECT id, nombre, descripcion, estatus FROM productos WHERE id=?", [product_id])
    row = cursor.fetchone()
    if row:
        logger.debug(f"Se encontraron {len(row)} productos")
        return ItemResponse(id=row[0], nombre=row[1], descripcion=row[2], estatus=row[3])
    return None

def update_product(cursor, product_id: int, item: ItemUpdate):
    cursor.execute(
        "UPDATE productos SET nombre=?, descripcion=?, estatus=? WHERE id=?",
        [item.nombre, item.descripcion, item.estatus, product_id]
    )
    logger.info(f"Producto actualizado con ID: {product_id}")
    return get_product(cursor, product_id)

def delete_product(cursor, product_id: int):
    cursor.execute("DELETE FROM productos WHERE id=?", [product_id])
    #row = cursor.fetchone()
    if cursor.rowcount == 0:    
        logger.warning(f"Producto con ID {product_id} no encontrado para eliminar")
        return None
    logger.info(f"Producto eliminado con ID: {product_id}")    
    return {"message": f"Producto con id {product_id} eliminado"}
