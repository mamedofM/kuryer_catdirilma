import sqlite3
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from src.db.dependencies import get_db
from src.statuses import service
from src.statuses.transitions import OrderStatus

router = APIRouter(prefix="/orders", tags=["statuses"])

Db = Annotated[sqlite3.Connection, Depends(get_db)]


class StatusChange(BaseModel):
    status: OrderStatus


@router.patch("/{order_id}/status")
def change_status(order_id: int, payload: StatusChange, db: Db) -> dict:
    try:
        return service.change_status(db, order_id, payload.status)
    except service.OrderNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except service.InvalidTransitionError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("/{order_id}/history")
def get_history(order_id: int, db: Db) -> list[dict]:
    try:
        return service.get_history(db, order_id)
    except service.OrderNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
