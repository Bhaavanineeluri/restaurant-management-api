from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.roles import require_roles
from database import get_db
from models.audit import AuditLog

router = APIRouter(prefix="/audit", tags=["Audit"])

@router.get("/")
def get_logs(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["Admin"]))
):
    return db.query(AuditLog).all()

@router.post("/")
def add_log(
    action: str,
    username: str,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["Admin"]))
):

    log = AuditLog(
        action=action,
        username=username
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log



