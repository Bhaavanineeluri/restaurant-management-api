from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/order-confirmation/{order_id}")
def order_confirmation(order_id: int):
    return {
        "message": f"Order {order_id} has been placed successfully."
    }
    
@router.post("/order-ready/{order_id}")
def order_ready(order_id: int):
    return {
        "message": f"Order {order_id} is ready for pickup."
    }
    
@router.post("/table-reservation/{table_id}")
def table_reservation(table_id: int):
    return {
        "message": f"Table {table_id} has been reserved successfully."
    }
    
