from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from core.security import SECRET_KEY, ALGORITHM

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")

        db_user = db.query(User).filter(User.email == email).first()

        if not db_user:
            raise HTTPException(
        status_code=401,
        detail="User not found"
            )    

        return {
            "id": db_user.id,
            "email": db_user.email,
            "role": db_user.role
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )