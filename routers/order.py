from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.roles import require_roles
from database import get_db
from models.order import Order
from models.menu import Menu
from models.table import Table
from schemas.order import OrderCreate


router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post(
    "/",
    summary="Create Order",
    description="Creates a new customer order.\n\n🔒 Access: Customer, Waiter, Manager"
)
def create_order(
    data: OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["customer", "waiter","manager"]))
):

    menu = db.query(Menu).filter(Menu.id == data.menu_id).first()

    if not menu:
        raise HTTPException(status_code=404, detail="Menu item not found")
    table = db.query(Table).filter(Table.id == data.table_id).first()

    if not table:
        raise HTTPException(status_code=404, detail="Table not found")

    total = menu.price * data.quantity

    order = Order(
    customer_name=data.customer_name,
    table_id=data.table_id,
    menu_id=data.menu_id,
    quantity=data.quantity,
    total_amount=total,
    restaurant_id=table.restaurant_id,
    user_id=current_user["id"]
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order

@router.get(
    "/",
    summary="Get All Orders",
    description="Returns all customer orders.\n\n🔒 Access: Admin, Manager, Waiter"
)
def get_orders(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager", "waiter","chef"]))
):
    return db.query(Order).all()

@router.get(
    "/{order_id}",
    summary="Get Order Details",
    description="Returns details of a specific order.\n\n🔒 Access: Admin, Manager, Waiter"
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager", "waiter"]))
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order

@router.put(
    "/{order_id}",
    summary="Update Order Status",
    description="Updates the status of an existing order.\n\n🔒 Access: Admin, Manager, Waiter"
)
def update_order(
    order_id: int,
    status: str,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager", "waiter"]))
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = status

    db.commit()

    return order

@router.delete(
    "/{order_id}",
    summary="Cancel Order",
    description="Cancels an existing order.\n\n🔒 Access: Customer, Waiter, Manager"
)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["customer", "manager", "waiter"]))
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    db.delete(order)
    db.commit()

    return {"message": "Order cancelled successfully"}