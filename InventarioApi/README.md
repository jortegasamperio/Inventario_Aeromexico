## Requisitos

- Python 3.10+
- Java instalado (JDK)
- agregar variables de entorno
-   Nombre: JAVA_HOME
-   Valor: C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot
- Edita la variable Path y agrega:
-   valor: %JAVA_HOME%\bin
- Ejecutar comandos en PowerShell
-   $env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot"
-   $env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
- ejecutar archivo revisarRuta.py para corroborar que si se encuentra correcto y -
- encuentra  el archivo jvm.dll

- Descargar el archivo `h2.jar` desde https://www.h2database.com/html/main.html y colocarlo en la raíz del proyecto

## Instalar dependencias

```bash
pip install -r requirements.txt

Run Proyecto

python -m uvicorn App.main:app --reload