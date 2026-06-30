from fastapi import FastAPI
from routers.auth import router as auth_router
from routers.restaurant import router as restaurant_router
from routers.table import router as table_router
from routers.menu import router as menu_router
from routers.order import router as order_router
from routers.kitchen import router as kitchen_router
from routers.billing import router as billing_router
from routers.inventory import router as inventory_router
from routers.reports import router as reports_router
from routers.notifications import router as notification_router
from routers.audit import router as audit_router












app = FastAPI(title="Restaurant Management API")

from fastapi.openapi.utils import get_openapi



app.include_router(auth_router)
app.include_router(restaurant_router)
app.include_router(table_router)
app.include_router(menu_router)
app.include_router(order_router)
app.include_router(kitchen_router)
app.include_router(billing_router)
app.include_router(inventory_router)
app.include_router(reports_router)
app.include_router(notification_router)
app.include_router(audit_router)


@app.get("/")
def home():
    return {"message": "Restaurant Management API"}

