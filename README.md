# FinGuard AI (FastAPI) – Financial Risk Scoring API

FinGuard AI is a lightweight **FastAPI** service that simulates a **financial risk scoring** engine for transactions.  
It is designed as a clean, modular backend project showcasing **API design**, **Pydantic validation**, and **service-layer architecture**.

## Features
- ✅ Health check endpoint
- ✅ Transaction risk scoring endpoint
- ✅ OpenAPI/Swagger documentation at `/docs`
- ✅ Modular structure (`api`, `models`, `services`)
- ✅ Automated tests with Pytest

## Project Structure
```
finguard-ai/
├── app/
│ ├── main.py
│ ├── api/
│ ├── models/
│ ├── services/
│ └── core/
├── tests/
├── requirements.txt
└── .gitignore
```

## Run Locally
1) Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate
```
2) Install dependencies:
```bash
pip install -r requirements.txt
```
3) Start the server:
```bash
uvicorn app.main:app --reload --port 8000
```
4) Open:
```text
API root: http://127.0.0.1:8000/
Swagger UI: http://127.0.0.1:8000/docs
Health: http://127.0.0.1:8000/health
```
## API Endpoints
### GET /health
Returns service status.

### POST /risk/score
Receives a transaction payload and returns a risk score.

Example request:
```bash
curl -X POST "http://127.0.0.1:8000/risk/score" \
  -H "Content-Type: application/json" \
  -d '{"tx_id":"t1","user_id":"u1","amount":1500,"currency":"CRC","merchant":"online","country":"CR","channel":"web","timestamp":"2026-02-02T07:28:47.868Z"}'
  ```

## Notes
This project is intended for portfolio and academic purposes, focusing on backend structure and API best practices.