from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.roles import require_roles
from database import get_db
from models.menu import Menu
from schemas.menu import MenuCreate
from core.dependencies import get_current_user
from fastapi import UploadFile, File
import shutil
import os

router = APIRouter(prefix="/menu", tags=["Menu"])

@router.post(
    "/",
    summary="Add Menu Item",
    description="Adds a new menu item to the restaurant menu.\n\n🔒 Access: Admin, Manager"
)
def add_menu(
    data: MenuCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    menu = Menu(**data.model_dump())
    db.add(menu)
    db.commit()
    db.refresh(menu)
    return menu


@router.get(
    "/",
    summary="Get All Menu Items",
    description="Returns all menu items.\n\n🔒 Access: Everyone"
)
def get_menu(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(Menu).all()

@router.get(
    "/{menu_id}",
    summary="Get Menu Item",
    description="Returns details of a menu item by its ID.\n\n🔒 Access: Everyone"
)
def get_menu_item(
    menu_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin","manager"]))
):
    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(status_code=404, detail="Menu item not found")

    return menu

@router.put(
    "/{menu_id}",
    summary="Update Menu Item",
    description="Updates an existing menu item.\n\n🔒 Access: Admin, Manager"
)
def update_menu(
    menu_id: int,
    data: MenuCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(status_code=404, detail="Menu item not found")

    menu.name = data.name
    menu.category = data.category
    menu.price = data.price
    menu.description = data.description
    menu.restaurant_id = data.restaurant_id

    db.commit()
    db.refresh(menu)

    return menu

@router.delete(
    "/{menu_id}",
    summary="Delete Menu Item",
    description="Deletes a menu item.\n\n🔒 Access: Admin"
)
def delete_menu(
    menu_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin"]))
):
    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(status_code=404, detail="Menu item not found")

    db.delete(menu)
    db.commit()

    return {"message": "Menu item deleted successfully"}    

@router.post(
    "/{menu_id}/upload-image",
    summary="Upload Menu Image",
    description="Uploads an image for a menu item.\n\n🔒 Access: Admin, Manager"
)
def upload_menu_image(
    menu_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin","manager"]))
):

    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu Item Not Found"
        )

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    menu.image = file_path

    db.commit()

    return {
        "message": "Image Uploaded Successfully",
        "image_path": file_path
    }