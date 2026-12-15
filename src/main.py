from fastapi import FastAPI

from src.couriers.router import router as couriers_router
from src.logging_config import add_request_logging, setup_logging
from src.orders.router import router as orders_router

setup_logging()
app = FastAPI()
add_request_logging(app)
app.include_router(orders_router)
app.include_router(couriers_router)


@app.get("/health")
def health():
    return {"status": "ok"}
