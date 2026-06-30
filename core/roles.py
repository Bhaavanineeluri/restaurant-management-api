from fastapi import Depends, HTTPException, status
from core.dependencies import get_current_user


def require_roles(allowed_roles):

    def role_checker(current_user=Depends(get_current_user)):

        user_role = current_user["role"].strip().lower()

        allowed = [role.strip().lower() for role in allowed_roles]

        print("USER ROLE :", user_role)
        print("ALLOWED   :", allowed)

        if user_role not in allowed:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access Denied"
            )

        return current_user

    return role_checker