import logging
import sqlite3
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from src.couriers.repository import CourierRepository
from src.db.dependencies import get_db

logger = logging.getLogger("app.couriers")
router = APIRouter(prefix="/couriers", tags=["couriers"])

DbConn = Annotated[sqlite3.Connection, Depends(get_db)]


class CourierCreate(BaseModel):
    name: str
    phone: str | None = None


@router.post("", status_code=201)
def create_courier(payload: CourierCreate, conn: DbConn):
    repo = CourierRepository(conn)
    try:
        courier = repo.create(name=payload.name, phone=payload.phone)
    except ValueError as exc:
        logger.warning("Invalid courier data: %s", exc)
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    logger.info("Courier created: id=%s name=%s", courier.id, courier.name)
    return {"id": courier.id, "name": courier.name, "phone": courier.phone}


@router.get("")
def list_couriers(conn: DbConn):
    repo = CourierRepository(conn)
    couriers = repo.list_all()
    logger.info("Listed couriers: count=%s", len(couriers))
    return [{"id": c.id, "name": c.name, "phone": c.phone} for c in couriers]
