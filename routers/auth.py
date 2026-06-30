from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.user import UserCreate
from schemas.user import UserLogin
from core.security import (
    create_access_token,
    create_refresh_token,
    verify_password,
    hash_password
)
from core.security import verify_password
from jose import jwt, JWTError
from core.security import SECRET_KEY, ALGORITHM
from schemas.user import RefreshToken

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hash_password(user.password),   # We'll hash this later
        role=user.role.strip().lower()  # Ensure role is stored in lowercase    
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User Registered Successfully"
    }

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid Email or Password")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid Email or Password")

    acess_token = create_access_token(
        {
            "sub": db_user.email,
            "role": db_user.role.strip().lower()  # Ensure role is stored in lowercase
        }
    )
    refresh_token = create_refresh_token(
        {
            "sub": db_user.email,
            "role": db_user.role.strip().lower()
        }
    )
    print(db_user.role)
    return {
        "access_token": acess_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "role": db_user.role.strip().lower(),  # Ensure role is stored in lowercase
        "message": "Login Successful"
    }

@router.post("/refresh")
def refresh_token(refresh: RefreshToken):

    try:
        payload = jwt.decode(
            refresh.refresh_token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")
        role = payload.get("role")


        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid Refresh Token"
            )

        access_token = create_access_token(
            {
                "sub": email,
                "role": role
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid Refresh Token"
        )