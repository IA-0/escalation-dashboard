# Roma AI — Escalation Dashboard

Dashboard para gestionar conversaciones de WhatsApp que un bot de atención al cliente no pudo resolver y requieren intervención humana.

Primer módulo del portfolio Roma AI (WhatsApp-first AI platform enterprise).

## Stack

- **Backend**: FastAPI + SQLite
- **Frontend** (Día 2): HTML + HTMX

## Estructura

```
escalation-dashboard/
├── app/
│   ├── main.py        # FastAPI app y endpoints
│   ├── models.py      # Pydantic models
│   └── database.py    # Conexión SQLite e inicialización
├── seed_data.py       # Datos de ejemplo
├── requirements.txt
└── README.md
```

## Setup local

```bash
# 1. Crear entorno virtual
python -m venv venv
source venv/bin/activate   # Linux/Mac
# venv\Scripts\activate    # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Cargar datos de ejemplo
python seed_data.py

# 4. Correr el servidor
uvicorn app.main:app --reload
```

El servidor queda en `http://localhost:8000`.

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/api/escalations` | Lista todas las escalaciones |
| `GET` | `/api/escalations?status=pending` | Filtra por estado (`pending` o `resolved`) |
| `POST` | `/api/escalations/{id}/resolve` | Marca una escalación como resuelta |
| `GET` | `/docs` | Swagger UI interactivo |

## Ejemplos curl

```bash
# Listar todas
curl http://localhost:8000/api/escalations

# Solo pendientes
curl "http://localhost:8000/api/escalations?status=pending"

# Resolver la escalación ID 1
curl -X POST http://localhost:8000/api/escalations/1/resolve
```
