from database import Base, engine
from models.user import User
from models.restaurant import Restaurant
from models.table import Table
from models.menu import Menu
from models.order import Order
from models.billing import Bill
from models.inventory import Inventory
from models.audit import AuditLog



Base.metadata.create_all(bind=engine)

print("Tables Created")