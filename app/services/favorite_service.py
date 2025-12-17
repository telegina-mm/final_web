from sqlalchemy.orm import Session

from app.database.models import Favorite


class FavoriteService:
    async def get_favorites(
        self, db: Session, user_id: int, skip: int = 0, limit: int = 100
    ) -> list[Favorite]:
        return (
            db.query(Favorite)
            .filter(Favorite.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    async def add_favorite(self, db: Session, user_id: int, post_id: int) -> Favorite:
        existing = (
            db.query(Favorite)
            .filter(Favorite.user_id == user_id, Favorite.post_id == post_id)
            .first()
        )
        if existing:
            return existing

        favorite = Favorite(user_id=user_id, post_id=post_id)
        db.add(favorite)
        db.commit()
        db.refresh(favorite)
        return favorite

    async def remove_favorite(self, db: Session, user_id: int, post_id: int) -> bool:
        favorite = (
            db.query(Favorite)
            .filter(Favorite.user_id == user_id, Favorite.post_id == post_id)
            .first()
        )
        if not favorite:
            return False

        db.delete(favorite)
        db.commit()
        return True

    async def is_favorite(self, db: Session, user_id: int, post_id: int) -> bool:
        favorite = (
            db.query(Favorite)
            .filter(Favorite.user_id == user_id, Favorite.post_id == post_id)
            .first()
        )
        return favorite is not None


favorite_service = FavoriteService()

