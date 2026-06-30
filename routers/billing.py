from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.roles import require_roles
from database import get_db
from models.billing import Bill
from models.order import Order
from schemas.billing import BillCreate, PaymentUpdate

router = APIRouter(prefix="/billing", tags=["Billing"])

@router.post(
    "/",
    summary="Generate Bill",
    description="Generates a bill for an order.\n\n🔒 Access: Admin, Manager"
)
def generate_bill(
    data: BillCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):

    order = db.query(Order).filter(Order.id == data.order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    subtotal = order.total_amount
    total = subtotal + data.tax - data.discount

    bill = Bill(
        order_id=data.order_id,
        subtotal=subtotal,
        tax=data.tax,
        discount=data.discount,
        total=total
    )

    db.add(bill)
    db.commit()
    db.refresh(bill)

    return bill

@router.get(
    "/",
    summary="Get All Bills",
    description="Returns all generated bills.\n\n🔒 Access: Admin, Manager"
)
def get_bills(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager", "waiter", "customer"]))
):
    return db.query(Bill).all()

@router.get(
    "/{bill_id}",
    summary="Get Bill Details",
    description="Returns details of a specific bill.\n\n🔒 Access: Admin, Manager, Customer"
)
def get_bill(
    bill_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin","manager","customer"]))
):

    bill = db.query(Bill).filter(Bill.id == bill_id).first()

    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")

    return bill
@router.put(
    "/{bill_id}",
    summary="Update Payment Status",
    description="Updates the payment status of a bill.\n\n🔒 Access: Admin, Manager"
)
def update_payment(
    bill_id: int,
    data: PaymentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))       
):

    bill = db.query(Bill).filter(Bill.id == bill_id).first()

    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")

    bill.payment_status = data.payment_status

    db.commit()
    db.refresh(bill)

    return bill

