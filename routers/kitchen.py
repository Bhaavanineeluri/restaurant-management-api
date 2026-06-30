from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.roles import require_roles
from database import get_db
from models.order import Order

router = APIRouter(prefix="/kitchen", tags=["Kitchen"])

@router.get(
    "/pending",
    summary="View Pending Orders",
    description="Returns all pending kitchen orders.\n\n🔒 Access: Chef only"
)
def pending_orders(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["chef"]))
):
    return db.query(Order).filter(Order.status == "Pending").all()

@router.put(
    "/{order_id}/status",
    summary="Update Order Status",
    description="Updates the preparation status of an order.\n\n🔒 Access: Chef"
)
def preparing_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["chef"]))
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = "Preparing"

    db.commit()

    return {
        "message": "Order is being prepared"
    }
    
@router.get(
    "/ready",
    summary="Ready for Delivery",
    description="Returns all orders ready to be served.\n\n🔒 Access: Chef, Waiter, Manager"
)
def ready_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["chef"]))
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = "Ready"

    db.commit()

    return {
        "message": "Order is ready"
    }
    
@router.put("/complete/{order_id}")
def complete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["chef"]))
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = "Completed"

    db.commit()

    return {
        "message": "Order completed"
    }
    
@router.post(
    "/",
    summary="completed orders",
    description="completed orders.\n\n🔒 Access: chef"
)
def completed_orders(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["chef"]))
):
    return db.query(Order).filter(Order.status == "Completed").all()