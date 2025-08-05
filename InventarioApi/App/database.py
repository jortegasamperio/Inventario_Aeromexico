import jaydebeapi
import os

H2_JAR_PATH = os.path.abspath("h2.jar")

conn = jaydebeapi.connect(
    "org.h2.Driver",
    "jdbc:h2:mem:inventario;DB_CLOSE_DELAY=-1",
    ["", ""],
    H2_JAR_PATH
)

def get_cursor():
    return conn.cursor()

