from fastapi import Depends, HTTPException, Header, status
from typing import Optional
from sqlalchemy.orm import Session

from app.database.base import get_db
from app.database.models import User


async def get_current_user(
    x_user_id: Optional[int] = Header(None, alias="X-User-Id"),
    db: Session = Depends(get_db),
) -> User:
    # Простая проверка по user_id из заголовка (для лабораторной работы)
    if x_user_id is None:
        # Если заголовка нет, берем первого пользователя (для простоты)
        user = db.query(User).first()
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found. Please register first.",
            )
        return user
    
    user = db.query(User).filter(User.id == x_user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    return user


async def get_current_admin_user(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions",
        )
    return current_user

