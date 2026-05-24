# Locotos Watch Later Service

Microservicio independiente para la funcionalidad "Ver Más Tarde" en la plataforma Locotos. Basado en FastAPI y MongoDB, siguiendo la misma estructura que el microservicio de favoritos.

## 🚀 Instalación y arranque rápido

1. Clona el repositorio y entra a la carpeta:
   ```bash
   git clone <url-del-repo>
   cd locotos-watch-later-service
   ```
2. Copia el archivo de ejemplo de variables de entorno y edítalo:
   ```bash
   cp .env.example .env
   # Edita los valores según tu entorno
   ```
3. Instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicia el microservicio:
   ```bash
   uvicorn app.main:app --reload --port 3011
   ```

## 🧩 Endpoints principales

- `POST   /watch-later`         → Agrega un contenido a la lista "ver más tarde"
- `GET    /watch-later/{user_id}` → Lista los contenidos "ver más tarde" de un usuario
- `DELETE /watch-later/{user_id}/{content_id}` → Elimina un contenido de la lista

## 🐳 Docker (opcional)

1. Crea un archivo `.env` como el ejemplo.
2. Construye e inicia el contenedor:
   ```bash
   docker build -t locotos-watch-later .
   docker run --env-file .env -p 3011:3011 locotos-watch-later
   ```

## 📦 Variables de entorno

- `PORT`           → Puerto de escucha (por defecto 3011)
- `MONGO_URI`      → URL de conexión a MongoDB
- `MONGO_DB_NAME`  → Nombre de la base de datos

## 📚 Notas
- Este microservicio es totalmente independiente y tolerante a fallos de otros módulos.
- Compatible con el frontend Locotos y otros microservicios.
- Si necesitas migrar, solo copia la carpeta y sigue los pasos de arriba.
