from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.database.models import User
from app.models.rating import Rating as RatingModel, RatingCreate
from app.services.rating_service import rating_service

router = APIRouter(prefix="/api/ratings", tags=["ratings"])


@router.post("", response_model=RatingModel, status_code=status.HTTP_201_CREATED)
async def create_rating(
    rating: RatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_rating = await rating_service.create_or_update_rating(db, rating, current_user.id)
    return RatingModel(
        id=new_rating.id,
        userId=new_rating.user_id,
        postId=new_rating.post_id,
        value=new_rating.value,
        createdAt=new_rating.created_at,
    )


@router.delete("/post/{post_id}")
async def delete_rating(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    success = await rating_service.delete_rating(db, current_user.id, post_id)
    if not success:
        raise HTTPException(status_code=404, detail="Rating not found")
    return {"message": "Rating deleted successfully"}

