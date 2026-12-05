# DrinkAdvisor API – Taller 3 (APEX + MongoDB)

ISIS1511 – Fundamentos de Bases de Datos · Universidad de los Andes
Estudiante: David Santiago Contreras Pachón

API REST en **FastAPI + PyMongo** que conecta la aplicación Oracle APEX de DrinkAdvisor con **MongoDB Atlas** para manejar los comentarios y eventos de los bares.

- API desplegada en Render: https://drinkadvisor-api-jlg1.onrender.com
- Documentación interactiva: https://drinkadvisor-api-jlg1.onrender.com/docs

## Endpoints

| Método | Ruta | Colección | Descripción |
| --- | --- | --- | --- |
| GET | `/bares/{bar_id}/comentarios` | `comentarios_bares` | Comentarios del bar, del más reciente al más antiguo |
| POST | `/bares/{bar_id}/comentarios` | `comentarios_bares` | Crea un comentario (`texto`, `autor`, `calificacion` opcional de 1 a 5) |
| GET | `/bares/{bar_id}/eventos` | `eventos` | Eventos del bar, del más reciente al más antiguo |
| POST | `/bares/{bar_id}/eventos` | `eventos` | Crea un evento con `nombre` obligatorio y campos libres según su tipo |

## Archivos

- `mongo-api.py`: código de la API.
- `requirements.txt`: dependencias (`fastapi`, `uvicorn`, `pymongo`).
- `f58810.sql`: exportación de la aplicación APEX (DrinkAdvisor Admin, ID 58810).

## Despliegue en Render

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn mongo-api:app --host 0.0.0.0 --port $PORT`
- Variable de entorno: `MONGO_URI` con la cadena de conexión de MongoDB Atlas (la base usada es `drinkadvisor`).
