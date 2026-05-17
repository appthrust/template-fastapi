import os
from fastapi import FastAPI

app = FastAPI(title="AppThrust FastAPI Template")

@app.get("/")
def read_root():
    return {"service": "fastapi", "databaseConfigured": bool(os.getenv("DATABASE_URL"))}

@app.get("/healthz", status_code=204)
def healthz():
    return None
