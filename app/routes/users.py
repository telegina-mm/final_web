from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.database.models import User
from app.models.user import UserCreate, UserUpdate, User as UserModel
from app.services.user_service import user_service

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("", response_model=list[UserModel])
async def get_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    search: str | None = Query(None),
    db: Session = Depends(get_db),
):
    users = await user_service.get_all_users(db, skip=skip, limit=limit, search=search)
    return [
        UserModel(
            id=u.id,
            username=u.username,
            email=u.email,
            role=u.role,
            createdAt=u.created_at.isoformat(),
        )
        for u in users
    ]


@router.get("/{user_id}", response_model=UserModel)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = await user_service.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return UserModel(
        id=user.id,
        username=user.username,
        email=user.email,
        role=user.role,
        createdAt=user.created_at.isoformat(),
    )


@router.post("", response_model=UserModel, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    try:
        user = await user_service.create_user(db, user_data)
        return UserModel(
            id=user.id,
            username=user.username,
            email=user.email,
            role=user.role,
            createdAt=user.created_at.isoformat(),
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        ) from None


@router.put("/{user_id}", response_model=UserModel)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        user = await user_service.update_user(db, user_id, user_data, current_user)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return UserModel(
            id=user.id,
            username=user.username,
            email=user.email,
            role=user.role,
            createdAt=user.created_at.isoformat(),
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        ) from None


@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        success = await user_service.delete_user(db, user_id, current_user)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return {"message": "User deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=str(e)
        ) from None


@router.post("/{user_id}/subscribe")
async def subscribe(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        success = await user_service.subscribe(db, current_user.id, user_id)
        if not success:
            return {"message": "Already subscribed"}
        return {"message": "Subscribed successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        ) from None


@router.delete("/{user_id}/subscribe")
async def unsubscribe(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    success = await user_service.unsubscribe(db, current_user.id, user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Subscription not found"
        )
    return {"message": "Unsubscribed successfully"}
