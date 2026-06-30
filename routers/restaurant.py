from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.restaurant import Restaurant
from schemas.restaurant import RestaurantCreate
from core.dependencies import get_current_user
from core.roles import require_roles


router = APIRouter(prefix="/restaurants", tags=["Restaurant"])

@router.post(
    "/",
    summary="Create Restaurant",
    description="Creates a new restaurant.\n\n🔒 Access: Admin only"
)
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["Admin"]))
):

    restaurant = Restaurant(**restaurant.model_dump())

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    return restaurant




@router.get(
    "/",
    summary="restaurant by id",
    description="🔒 Access: Admin, Manager"
)
def get_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["admin", "manager"]))
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    return restaurant


@router.put(
    "/{restaurant_id}",
    summary="Update Restaurant",
    description="🔒 Access: Admin only"
)
def update_restaurant(
    restaurant_id: int,
    data: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["Admin"]))
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    restaurant.name = data.name
    restaurant.address = data.address
    restaurant.phone = data.phone
    restaurant.email = data.email

    db.commit()
    db.refresh(restaurant)

    return restaurant

@router.delete(
    "/{restaurant_id}",
    summary="Delete Restaurant",
    description="🔒 Access: Admin only"
)
def delete_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["Admin"]))
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    db.delete(restaurant)
    db.commit()

    return {"message": "Restaurant deleted successfully"}