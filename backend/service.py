from backend.data_store import USERS, ORDERS

def get_user(user_id: int):
    return USERS.get(user_id)

def get_order(order_id: int):
    return ORDERS.get(order_id)
