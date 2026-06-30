from sqlalchemy import Column, Integer, Float, String, ForeignKey
from database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Bill(Base):
    __tablename__ = "bills"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    subtotal = Column(Float, nullable=False)
    tax = Column(Float, nullable=False)
    discount = Column(Float, default=0)
    total = Column(Float, nullable=False)
    payment_status = Column(String(20), default="Pending")
    order_id = Column(
    Integer,
    ForeignKey("orders.id"),
    nullable=False)
    order = relationship(
    "Order",
    back_populates="bill")