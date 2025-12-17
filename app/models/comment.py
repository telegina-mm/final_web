from datetime import datetime

from pydantic import BaseModel, Field


class Comment(BaseModel):
    id: int
    content: str
    authorId: int
    postId: int
    parentCommentId: int | None = None
    createdAt: datetime
    updatedAt: datetime


class CommentCreate(BaseModel):
    content: str = Field(min_length=1, description="Content must not be empty")
    postId: int
    parentCommentId: int | None = None


class CommentUpdate(BaseModel):
    content: str = Field(min_length=1, description="Content must not be empty")

