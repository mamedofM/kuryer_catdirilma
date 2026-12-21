
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from src.orders.router import router as orders_router
from src.statuses.router import router as statuses_router

app = FastAPI()
app.include_router(orders_router)
app.include_router(statuses_router)

INDEX_FILE = Path(__file__).resolve().parent / "static" / "index.html"


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(INDEX_FILE)


@app.get("/health")
def health():
    return {"status": "ok"}

