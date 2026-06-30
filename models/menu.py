from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
class Menu(Base):
    __tablename__ = "menu"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String(255))
    restaurant_id = Column(
    Integer,
    ForeignKey("restaurants.id"),
    nullable=False)
    image = Column(String(255), nullable=True)
    restaurant = relationship(
    "Restaurant",
    back_populates="menu_items")
    orders = relationship("Order", back_populates="menu")