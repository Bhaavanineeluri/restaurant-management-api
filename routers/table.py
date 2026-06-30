from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.roles import require_roles
from database import get_db
from models.table import Table
from schemas.table import TableCreate

router = APIRouter(prefix="/tables", tags=["Tables"])

@router.post(
    "/",
    summary="Add Table",
    description="Adds a new table to a restaurant.\n\n🔒 Access: Admin, Manager"
)
def add_table(
    data: TableCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    table = Table(**data.model_dump())
    db.add(table)
    db.commit()
    db.refresh(table)
    return table

@router.get(
    "/",
    summary="Get All Tables",
    description="Returns all tables with their current status.\n\n🔒 Access: Admin, Manager, Waiter, Customer"
)
def get_tables(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager","waiter","customer"]))
):
    return db.query(Table).all()

@router.put(
    "/{table_id}",
    summary="Update Table",
    description="Updates table details.\n\n🔒 Access: Admin, Manager"
)
def update_table(
    table_id: int,
    data: TableCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    table = db.query(Table).filter(Table.id == table_id).first()

    if not table:
        raise HTTPException(status_code=404, detail="Table not found")

    table.table_number = data.table_number
    table.capacity = data.capacity
    table.restaurant_id = data.restaurant_id

    db.commit()
    db.refresh(table)

    return table

@router.delete(
    "/{table_id}",
    summary="Delete Table",
    description="Deletes a table.\n\n🔒 Access: Admin, Manager"
)
def delete_table(
    table_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    table = db.query(Table).filter(Table.id == table_id).first()

    if not table:
        raise HTTPException(status_code=404, detail="Table not found")

    db.delete(table)
    db.commit()

    return {"message": "Table deleted successfully"}

@router.put(
    "/reserve/{table_id}",
    summary="Reserve Table",
    description="Reserves a table for a customer.\n\n🔒 Access: Admin, Manager, Customer"
)
def reserve_table(
    table_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager","customer"]))
):
    table = db.query(Table).filter(Table.id == table_id).first()

    if not table:
        raise HTTPException(status_code=404, detail="Table not found")

    table.status = "Reserved"

    db.commit()

    return {"message": "Table reserved successfully"}