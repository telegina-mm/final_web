from datetime import datetime

from pydantic import BaseModel, Field


class Rating(BaseModel):
    id: int
    userId: int
    postId: int
    value: int
    createdAt: datetime


class RatingCreate(BaseModel):
    postId: int
    value: int = Field(ge=1, le=5, description="Rating must be between 1 and 5")

