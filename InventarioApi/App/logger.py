# App/logger.py

import logging

# Crear el logger
logger = logging.getLogger("inventario")
logger.setLevel(logging.DEBUG)

# Formato de los mensajes
formatter = logging.Formatter("[%(asctime)s] %(levelname)s - %(message)s")

# Handler de consola
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Evitar agregar múltiples veces si se recarga
if not logger.handlers:
    logger.addHandler(console_handler)

