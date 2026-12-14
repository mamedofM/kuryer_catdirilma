import sqlite3
from dataclasses import dataclass


@dataclass
class Courier:
    id: int
    name: str
    phone: str | None


class CourierRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn

    def create(self, name: str, phone: str | None = None) -> Courier:
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Courier name cannot be empty")
        cursor = self._conn.execute(
            "INSERT INTO couriers (name, phone) VALUES (?, ?)",
            (cleaned_name, phone),
        )
        self._conn.commit()
        courier_id = int(cursor.lastrowid)
        return Courier(id=courier_id, name=cleaned_name, phone=phone)

    def list_all(self) -> list[Courier]:
        rows = self._conn.execute(
            "SELECT id, name, phone FROM couriers ORDER BY id ASC"
        ).fetchall()
        return [Courier(id=row[0], name=row[1], phone=row[2]) for row in rows]

    def get_by_id(self, courier_id: int) -> Courier | None:
        row = self._conn.execute(
            "SELECT id, name, phone FROM couriers WHERE id = ?",
            (courier_id,),
        ).fetchone()
        if row is None:
            return None
        return Courier(id=row[0], name=row[1], phone=row[2])
