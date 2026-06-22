# Proyecto de Pruebas Automatizadas de API

Este proyecto contiene un set de pruebas automatizadas utilizando Python para validar los endpoints de creación de usuarios y cálculos.

## 🛠️ Requisitos e Instalación

Asegúrate de tener Python instalado y luego ejecuta los siguientes comandos en la terminal para configurar tu entorno:

```bash
# Crear el entorno virtual (si no lo tienes)
python -m venv .venv

# Activar el entorno virtual (Windows)
.venv\Scripts\activate

# Instalar las dependencias necesarias
pip install -r requirements.txt
```

## 🚀 Ejecución de las Pruebas

Para correr todos los archivos de prueba del proyecto (`pytest`), ejecuta en tu terminal:

```bash
pytest
```

## 📁 Estructura del Proyecto

* `create_user_test.py`: Pruebas de integración para la creación de usuarios.
* `api_stand_test.py`: Pruebas de los endpoints del backend.
* `configuration.py`: Configuración de URLs y rutas de la API.
* `data.py`: Diccionarios y cuerpos de datos para las peticiones.
