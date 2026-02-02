from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="FinGuard AI", version="1.0.0")
app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {
        "name": "FinGuard AI",
        "version": "1.0.0",
        "description": "AI-powered financial risk scoring API",
        "docs": "/docs"
    }

