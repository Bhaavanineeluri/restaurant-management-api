from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.roles import require_roles
from database import get_db
from models.inventory import Inventory
from schemas.inventory import InventoryCreate

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.post(
    "/",
    summary="Add Ingredient",
    description="Adds a new ingredient to inventory.\n\n🔒 Access: Admin, Manager"
)
def add_ingredient(
    data: InventoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    item = Inventory(**data.model_dump())

    db.add(item)
    db.commit()
    db.refresh(item)

    return item

@router.get(
    "/",
    summary="Get Inventory",
    description="Returns all inventory items.\n\n🔒 Access: Admin, Manager"
)
def get_inventory(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager", "waiter"]))
):
    return db.query(Inventory).all()

@router.put(
    "/{item_id}",
    summary="Update Inventory Item",
    description="Updates an inventory item.\n\n🔒 Access: Admin, Manager"
)
def stock_in(
    item_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):

    item = db.query(Inventory).filter(Inventory.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    item.quantity += quantity

    db.commit()

    return item

@router.put("/stock-out/{item_id}")
def stock_out(
    item_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):

    item = db.query(Inventory).filter(Inventory.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    if item.quantity < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    item.quantity -= quantity

    db.commit()

    return item

@router.get(
    "/low-stock",
    summary="Low Stock Alert",
    description="Returns ingredients with low stock.\n\n🔒 Access: Admin, Manager"
)
def low_stock(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):

    items = db.query(Inventory).all()

    low_stock_items = []

    for item in items:
        if item.quantity <= item.low_stock_limit:
            low_stock_items.append(item)

    return low_stock_items

