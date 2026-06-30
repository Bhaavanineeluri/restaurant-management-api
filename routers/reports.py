from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from core.roles import require_roles
from database import get_db
from models.order import Order
from models.menu import Menu

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get(
    "/revenue",
    summary="Revenue Report",
    description="Returns the restaurant revenue report.\n\n🔒 Access: Admin"
)
def revenue_report(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin"]))
):

    revenue = db.query(func.sum(Order.total_amount)).scalar()

    return {
        "total_revenue": revenue or 0
    }
    
@router.get(
    "/order-statistics",
    summary="Order Statistics",
    description="Returns statistics about customer orders.\n\n🔒 Access: Admin"
)
def order_statistics(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin"]))
):

    total_orders = db.query(Order).count()

    completed = db.query(Order).filter(
        Order.status == "Completed"
    ).count()

    pending = db.query(Order).filter(
        Order.status == "Pending"
    ).count()

    return {
        "total_orders": total_orders,
        "completed_orders": completed,
        "pending_orders": pending
    }
  
@router.get(
    "/daily-sales",
    summary="Daily Sales Report",
    description="Returns the daily sales report.\n\n🔒 Access: Admin"
)
def daily_sales(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin"]))
):

    sales = db.query(func.sum(Order.total_amount)).scalar()

    return {
        "today_sales": sales or 0
    }
    

@router.get(
    "/top-items",
    summary="Top Selling Items",
    description="Returns the most frequently ordered menu items.\n\n🔒 Access: Admin")
def top_items(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["Admin"]))
):

    items = (
        db.query(
            Menu.name,
            func.sum(Order.quantity).label("total_quantity")
        )
        .join(Menu, Menu.id == Order.menu_id)
        .group_by(Menu.name)
        .order_by(func.sum(Order.quantity).desc())
        .all()
    )

    return [
        {
            "menu_name": item.name,
            "total_quantity": item.total_quantity
        }
        for item in items
    ]
