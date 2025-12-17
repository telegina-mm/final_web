from sqlalchemy.orm import Session

from app.database.models import Comment
from app.models.comment import CommentCreate, CommentUpdate


class CommentService:
    async def get_comments_by_post(
        self, db: Session, post_id: int, skip: int = 0, limit: int = 100
    ) -> list[Comment]:
        return (
            db.query(Comment)
            .filter(Comment.post_id == post_id, Comment.parent_comment_id.is_(None))
            .offset(skip)
            .limit(limit)
            .all()
        )

    async def get_comment(self, db: Session, comment_id: int) -> Comment | None:
        return db.query(Comment).filter(Comment.id == comment_id).first()

    async def create_comment(
        self, db: Session, comment_data: CommentCreate, author_id: int
    ) -> Comment:
        comment = Comment(
            content=comment_data.content,
            author_id=author_id,
            post_id=comment_data.postId,
            parent_comment_id=comment_data.parentCommentId,
        )
        db.add(comment)
        db.commit()
        db.refresh(comment)
        return comment

    async def update_comment(
        self, db: Session, comment_id: int, comment_data: CommentUpdate, current_user_id: int, is_admin: bool = False
    ) -> Comment | None:
        comment = await self.get_comment(db, comment_id)
        if not comment:
            return None

        if not is_admin and comment.author_id != current_user_id:
            raise ValueError("You can only update your own comments")

        comment.content = comment_data.content
        db.commit()
        db.refresh(comment)
        return comment

    async def delete_comment(
        self, db: Session, comment_id: int, current_user_id: int, is_admin: bool = False
    ) -> bool:
        comment = await self.get_comment(db, comment_id)
        if not comment:
            return False

        if not is_admin and comment.author_id != current_user_id:
            raise ValueError("You can only delete your own comments")

        db.delete(comment)
        db.commit()
        return True


comment_service = CommentService()

