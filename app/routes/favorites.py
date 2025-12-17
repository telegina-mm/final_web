from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.database.models import User
from app.models.favorite import Favorite as FavoriteModel
from app.services.favorite_service import favorite_service

router = APIRouter(prefix="/api/favorites", tags=["favorites"])


@router.get("", response_model=list[FavoriteModel])
async def get_favorites(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    favorites = await favorite_service.get_favorites(db, current_user.id, skip=skip, limit=limit)
    return [
        FavoriteModel(
            id=f.id,
            userId=f.user_id,
            postId=f.post_id,
            createdAt=f.created_at,
        )
        for f in favorites
    ]


@router.post("/post/{post_id}", response_model=FavoriteModel, status_code=status.HTTP_201_CREATED)
async def add_favorite(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    favorite = await favorite_service.add_favorite(db, current_user.id, post_id)
    return FavoriteModel(
        id=favorite.id,
        userId=favorite.user_id,
        postId=favorite.post_id,
        createdAt=favorite.created_at,
    )


@router.delete("/post/{post_id}")
async def remove_favorite(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    success = await favorite_service.remove_favorite(db, current_user.id, post_id)
    if not success:
        raise HTTPException(status_code=404, detail="Favorite not found")
    return {"message": "Favorite removed successfully"}


@router.get("/post/{post_id}/check")
async def check_favorite(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    is_fav = await favorite_service.is_favorite(db, current_user.id, post_id)
    return {"isFavorite": is_fav}

