from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PostCreate(BaseModel):
    title: str
    content: str


class PostDB(PostCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
