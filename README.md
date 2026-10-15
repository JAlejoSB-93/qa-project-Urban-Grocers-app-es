# Proyecto Sprint 8 Pruebas de Automatización - Urban Grocers

### Descripción
Este proyecto contiene pruebas automatizadas desarrolladas en python para validar el comportamiento del campo "name" al crear kits the productos en la aplicación **Urban Grocers**.

El objetivo es verificar los códigos de respuesta HTTP y la correcta coincidencia de los datos según las reglas de negocio establecidas en los documentos de la API.

### Contenido

- configuration.py
- data.py
- sender_stand_request.py
- create_kit_name_kit_test.py
- gitignore

### Tecnologías y Técnicas Utilizadas
- **Lenguaje de Programación:** Python
- **Framework de Pruebas:** pytest
- **Librería de Solicitudes HTTP:** requests

### Documentación de la API
- **Fuente utilizada:** apiDoc

### Ejecución de las Pruebas

Antes de ejecutar las pruebas, se debe tener instalados los siguientes paquetes de Python:

- pytest
- requests

#### Para ejecutar las pruebas:
1. Actualiza la constante que contiene la URL que se encuentra en el archivo configuration.py, 
2. Usa la terminal y ejecuta el comando "pytest" seguido del nombre del archivo que contiene las pruebas.