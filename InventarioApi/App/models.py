from App.database import get_cursor

def init_db():
    cursor = get_cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INT PRIMARY KEY AUTO_INCREMENT,
            nombre VARCHAR(100) NOT NULL,
            descripcion VARCHAR(255),
            estatus BOOLEAN NOT NULL DEFAULT TRUE
        );
    """)
    cursor.close()

