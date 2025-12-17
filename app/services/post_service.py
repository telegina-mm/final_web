from sqlalchemy import func, or_, desc
from sqlalchemy.orm import Session

from app.database.models import Post, Rating, Favorite, Comment
from app.models.post import PostCreate, PostUpdate


class PostService:
    async def get_all_posts(
        self,
        db: Session,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None,
        author_id: int | None = None,
    ) -> list[Post]:
        query = db.query(Post)

        if search:
            query = query.filter(
                or_(
                    Post.title.ilike(f"%{search}%"),
                    Post.content.ilike(f"%{search}%"),
                )
            )

        if author_id:
            query = query.filter(Post.author_id == author_id)

        posts = query.order_by(desc(Post.created_at)).offset(skip).limit(limit).all()

        for post in posts:
            ratings = db.query(func.avg(Rating.value), func.count(Rating.id)).filter(
                Rating.post_id == post.id
            ).first()
            post.averageRating = float(ratings[0]) if ratings[0] else None
            post.ratingCount = ratings[1] or 0

            favorite_count = db.query(func.count(Favorite.id)).filter(
                Favorite.post_id == post.id
            ).scalar()
            post.favoriteCount = favorite_count or 0

            comment_count = db.query(func.count(Comment.id)).filter(
                Comment.post_id == post.id
            ).scalar()
            post.commentCount = comment_count or 0

        return posts

    async def get_post(self, db: Session, post_id: int) -> Post | None:
        post = db.query(Post).filter(Post.id == post_id).first()
        if post:
            ratings = db.query(func.avg(Rating.value), func.count(Rating.id)).filter(
                Rating.post_id == post.id
            ).first()
            post.averageRating = float(ratings[0]) if ratings[0] else None
            post.ratingCount = ratings[1] or 0

            favorite_count = db.query(func.count(Favorite.id)).filter(
                Favorite.post_id == post.id
            ).scalar()
            post.favoriteCount = favorite_count or 0

            comment_count = db.query(func.count(Comment.id)).filter(
                Comment.post_id == post.id
            ).scalar()
            post.commentCount = comment_count or 0
        return post

    async def create_post(
        self, db: Session, post_data: PostCreate, author_id: int
    ) -> Post:
        post = Post(
            title=post_data.title,
            content=post_data.content,
            author_id=author_id,
        )
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    async def update_post(
        self, db: Session, post_id: int, post_data: PostUpdate, current_user_id: int, is_admin: bool = False
    ) -> Post | None:
        post = await self.get_post(db, post_id)
        if not post:
            return None

        if not is_admin and post.author_id != current_user_id:
            raise ValueError("You can only update your own posts")

        if post_data.title is not None:
            post.title = post_data.title
        if post_data.content is not None:
            post.content = post_data.content

        db.commit()
        db.refresh(post)
        return post

    async def delete_post(
        self, db: Session, post_id: int, current_user_id: int, is_admin: bool = False
    ) -> bool:
        post = await self.get_post(db, post_id)
        if not post:
            return False

        if not is_admin and post.author_id != current_user_id:
            raise ValueError("You can only delete your own posts")

        db.delete(post)
        db.commit()
        return True

    async def fulltext_search(
        self, db: Session, query: str, skip: int = 0, limit: int = 10
    ) -> list[Post]:
        search_query = db.query(Post).filter(
            or_(
                Post.title.ilike(f"%{query}%"),
                Post.content.ilike(f"%{query}%"),
            )
        ).order_by(desc(Post.created_at)).offset(skip).limit(limit)

        posts = search_query.all()

        for post in posts:
            ratings = db.query(func.avg(Rating.value), func.count(Rating.id)).filter(
                Rating.post_id == post.id
            ).first()
            post.averageRating = float(ratings[0]) if ratings[0] else None
            post.ratingCount = ratings[1] or 0

            favorite_count = db.query(func.count(Favorite.id)).filter(
                Favorite.post_id == post.id
            ).scalar()
            post.favoriteCount = favorite_count or 0

            comment_count = db.query(func.count(Comment.id)).filter(
                Comment.post_id == post.id
            ).scalar()
            post.commentCount = comment_count or 0

        return posts


post_service = PostService()
