from fastapi import FastAPI

from src.orders.router import router as orders_router
from src.statuses.router import router as statuses_router

app = FastAPI()
app.include_router(orders_router)
app.include_router(statuses_router)


@app.get("/health")
def health():
    return {"status": "ok"}
