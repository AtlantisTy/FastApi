from sqlmodel import Field, SQLModel
from typing import Optional


class User(SQLModel, table=True):
    __tablename__ = "sys_user"  # 指定表名

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, max_length=50)
    email: str = Field(unique=True, index=True)