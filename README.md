# PROYECTO_OPENAI_PYTHON

Este proyecto consiste en la creación de una aplicación básica en Python que consume la API de OpenAI utilizando el modelo gpt-3.5-turbo, permitiendo enviar una consulta y recibir una respuesta generada por inteligencia artificial.

## Descripción

A través de este proyecto se implementa una consulta simple a la API de OpenAI, demostrando el uso de variables de entorno, la instalación de dependencias mediante un archivo `requirements.txt` y el manejo básico de excepciones en Python. 

## Estructura del Proyecto

- `venv/`: Entorno virtual de Python que contiene las dependencias del proyecto.
- `.env`: Archivo de variables de entorno donde se almacena la clave de la API de OpenAI y el Id de Organización.
- `main.py`: Archivo principal que ejecuta la consulta al modelo de OpenAI.
- `requirements.txt`: Archivo que contiene las dependencias necesarias para el proyecto.
- `README.md`: Documentación básica del proyecto.

## Archivo requirements.txt

Este archivo es fundamental, ya que permite instalar automáticamente las librerías necesarias para el correcto funcionamiento del proyecto.

Las dependencias utilizadas son:

- `openai`
- `python-dotenv`

## Variables de entorno

Para proteger la clave de la API de OpenAI, se utiliza un archivo `.env`. Este archivo no debe subirse al repositorio y debe contener la siguiente variable:

``env
- `OPENAI_API_KEY=tu_api_key_aqui`
- `OPENAI_ORG_ID=tu_id_org_aqui`

## GUÍA del Proyecto
  
  Instrucciones para ejecutar  

   1.-Crea el entorno virtual :

   `python -m venv venv`
   
   2.-Activa el entorno:

   `venv\Scripts\activate`

   3.-Crear el archivo requirements.txt con las dependencias del proyecto::

   `openai`
   `python-dotenv`

   4.-Instala las dependencias:

   `pip install -r requirements.txt`

   5.-Crear el archivo .env en la raíz del proyecto y agregar la clave de la API de OpenAI:

   `OPENAI_API_KEY=tu_api_key_aqui`

   6.-Crear el archivo main.py con el código principal que realiza la consulta a la API de OpenAI:

   `main.py`

   7.-Ejecuta la aplicación desde la consola:

   `python main.py`