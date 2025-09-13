from pydantic import BaseModel, Field
from typing import Optional

class SongCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    genre: Optional[str] = None
    length: int = Field(ge=0)


class SongRead(BaseModel):
    id: int
    name: str
    genre: str
    length: int

    class Config:
        from_attributes = True
