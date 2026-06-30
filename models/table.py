from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Table(Base):
    __tablename__ = "tables"

    id = Column(Integer, primary_key=True, index=True)
    table_number = Column(Integer, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False)
    status = Column(String(20), default="Available")
    restaurant_id = Column(
    Integer,
    ForeignKey("restaurants.id"),
    nullable=False
    )
    restaurant = relationship(
    "Restaurant",
    back_populates="tables")
    orders = relationship("Order", back_populates="table")