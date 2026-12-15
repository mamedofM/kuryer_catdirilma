from fastapi import FastAPI

from src.couriers.router import router as couriers_router
from src.orders.router import router as orders_router

app = FastAPI()
app.include_router(orders_router)
app.include_router(couriers_router)


@app.get("/health")
def health():
    return {"status": "ok"}
