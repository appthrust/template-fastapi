import os
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app = FastAPI(title="AppThrust FastAPI Template")

@app.get("/")
def read_root():
    return {"service": "fastapi", "databaseConfigured": bool(os.getenv("DATABASE_URL"))}

@app.get("/healthz", response_class=PlainTextResponse)
def healthz():
    return "ok"
