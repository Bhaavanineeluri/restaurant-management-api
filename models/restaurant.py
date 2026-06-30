from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Time
class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    
    opening_time = Column(Time, nullable=False)
    closing_time = Column(Time, nullable=False)
    menu_items = relationship(
    "Menu",
    back_populates="restaurant",
    cascade="all, delete-orphan"
    )
    tables = relationship(
    "Table",
    back_populates="restaurant",
    cascade="all, delete-orphan"
    )
    orders = relationship(
    "Order",
    back_populates="restaurant")