from sqlalchemy import Column, Integer, Float, String, ForeignKey
from database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100), nullable=False)
    table_id = Column(Integer, ForeignKey("tables.id"))
    menu_id = Column(Integer, ForeignKey("menu.id"))
    quantity = Column(Integer, nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String(30), default="Pending")
    
    restaurant_id = Column(
    Integer,
    ForeignKey("restaurants.id"),
    nullable=False)
    restaurant = relationship(
    "Restaurant",
    back_populates="orders"
    )
    user_id = Column(
    Integer,
    ForeignKey("users.id"),
    nullable=False)
    
    customer = relationship(
    "User",
    back_populates="orders")
    
    bill = relationship(
    "Bill",
    back_populates="order",
    uselist=False)
    table = relationship("Table", back_populates="orders")
    menu = relationship("Menu", back_populates="orders")