import sqlite3

from src.orders import repository as orders_repository
from src.statuses import repository
from src.statuses.transitions import OrderStatus, can_transition


class OrderNotFoundError(Exception):
    pass


class InvalidTransitionError(Exception):
    pass


def change_status(
    connection: sqlite3.Connection, order_id: int, new_status: OrderStatus
) -> dict:
    order = orders_repository.get_order(connection, order_id)
    if order is None:
        raise OrderNotFoundError(f"Order {order_id} not found")

    current = OrderStatus(order["status"])
    if not can_transition(current, new_status):
        raise InvalidTransitionError(
            f"Cannot change status from '{current}' to '{new_status}'"
        )

    # "with" bloku: ikisi də yazılır (commit), ya da heç biri (rollback)
    with connection:
        updated = orders_repository.update_status(
            connection, order_id, current, new_status
        )
        if not updated:
            # Oxuduqdan sonra başqa sorğu statusu dəyişib
            raise InvalidTransitionError("Order status was changed by another request")
        repository.add_history(connection, order_id, current, new_status)

    return orders_repository.get_order(connection, order_id)


def get_history(connection: sqlite3.Connection, order_id: int) -> list[dict]:
    if orders_repository.get_order(connection, order_id) is None:
        raise OrderNotFoundError(f"Order {order_id} not found")
    return repository.list_history(connection, order_id)
