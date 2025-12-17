from datetime import datetime

from pydantic import BaseModel


class Favorite(BaseModel):
    id: int
    userId: int
    postId: int
    createdAt: datetime

