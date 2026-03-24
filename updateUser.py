from typing import Optional

from sqlmodel import SQLModel, Field


class UserUpdateInput(SQLModel):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: Optional[str] = Field(default=None, max_length=50)
    email: Optional[str] = Field(default=None)