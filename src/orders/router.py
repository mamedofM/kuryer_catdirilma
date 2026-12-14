import sqlite3
from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict, Field

from src.db.dependencies import get_db
from src.orders import repository

router = APIRouter(prefix="/orders", tags=["orders"])

Db = Annotated[sqlite3.Connection, Depends(get_db)]


class OrderCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    address: str = Field(min_length=1)
    recipient_name: str = Field(min_length=1)


@router.post("", status_code=201)
def create_order(payload: OrderCreate, db: Db) -> dict:
    return repository.create_order(db, payload.address, payload.recipient_name)


@router.get("")
def list_orders(db: Db, status: str | None = None) -> list[dict]:
    return repository.list_orders(db, status)
