from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.database.models import User
from app.models.comment import Comment as CommentModel, CommentCreate, CommentUpdate
from app.services.comment_service import comment_service

router = APIRouter(prefix="/api/comments", tags=["comments"])


@router.get("/post/{post_id}", response_model=list[CommentModel])
async def get_comments(
    post_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    comments = await comment_service.get_comments_by_post(db, post_id, skip=skip, limit=limit)
    return [
        CommentModel(
            id=c.id,
            content=c.content,
            authorId=c.author_id,
            postId=c.post_id,
            parentCommentId=c.parent_comment_id,
            createdAt=c.created_at,
            updatedAt=c.updated_at,
        )
        for c in comments
    ]


@router.post("", response_model=CommentModel, status_code=status.HTTP_201_CREATED)
async def create_comment(
    comment: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_comment = await comment_service.create_comment(db, comment, current_user.id)
    return CommentModel(
        id=new_comment.id,
        content=new_comment.content,
        authorId=new_comment.author_id,
        postId=new_comment.post_id,
        parentCommentId=new_comment.parent_comment_id,
        createdAt=new_comment.created_at,
        updatedAt=new_comment.updated_at,
    )


@router.put("/{comment_id}", response_model=CommentModel)
async def update_comment(
    comment_id: int,
    comment: CommentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        updated_comment = await comment_service.update_comment(
            db, comment_id, comment, current_user.id, is_admin=current_user.role == "admin"
        )
        if not updated_comment:
            raise HTTPException(status_code=404, detail="Comment not found")
        return CommentModel(
            id=updated_comment.id,
            content=updated_comment.content,
            authorId=updated_comment.author_id,
            postId=updated_comment.post_id,
            parentCommentId=updated_comment.parent_comment_id,
            createdAt=updated_comment.created_at,
            updatedAt=updated_comment.updated_at,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=str(e)
        ) from None


@router.delete("/{comment_id}")
async def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        success = await comment_service.delete_comment(
            db, comment_id, current_user.id, is_admin=current_user.role == "admin"
        )
        if not success:
            raise HTTPException(status_code=404, detail="Comment not found")
        return {"message": "Comment deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=str(e)
        ) from None

