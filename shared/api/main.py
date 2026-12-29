
from fastapi import FastAPI

app = FastAPI(
    title="Northstar Digital Bank API",
    description="Synthetic banking and product management API for the AI Product Lab",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Northstar Digital Bank API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "northstar-api"
    }

