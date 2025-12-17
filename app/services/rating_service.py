from sqlalchemy.orm import Session

from app.database.models import Rating
from app.models.rating import RatingCreate


class RatingService:
    async def create_or_update_rating(
        self, db: Session, rating_data: RatingCreate, user_id: int
    ) -> Rating:
        existing = (
            db.query(Rating)
            .filter(Rating.user_id == user_id, Rating.post_id == rating_data.postId)
            .first()
        )

        if existing:
            existing.value = rating_data.value
            db.commit()
            db.refresh(existing)
            return existing

        rating = Rating(
            user_id=user_id,
            post_id=rating_data.postId,
            value=rating_data.value,
        )
        db.add(rating)
        db.commit()
        db.refresh(rating)
        return rating

    async def get_rating(self, db: Session, user_id: int, post_id: int) -> Rating | None:
        return (
            db.query(Rating)
            .filter(Rating.user_id == user_id, Rating.post_id == post_id)
            .first()
        )

    async def delete_rating(self, db: Session, user_id: int, post_id: int) -> bool:
        rating = await self.get_rating(db, user_id, post_id)
        if not rating:
            return False

        db.delete(rating)
        db.commit()
        return True


rating_service = RatingService()

