# Product Inventory (FastAPI + React)

Minimal product inventory CRUD app.

## Tech
- Backend: FastAPI + SQLAlchemy (PostgreSQL)
- Frontend: React (CRA) + Axios

## Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL running locally

## Configuration
- Set `DATABASE_URL` in `.env` :


## Run (Backend)
```bash
# from repo root
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy python-dotenv psycopg2-binary pydantic
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Run (Frontend)
```bash
cd frontend
npm i
npm start
```

Open:
- Frontend: `http://localhost:3000`
- Backend docs: `http://localhost:8000/docs`

## API (Backend)
- `GET /products`
- `GET /product/{id}`
- `POST /products`
- `PUT /products/{id}`
- `DELETE /products/{id}`

