from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.params import Depends
from sqlalchemy import text
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

import updateUser
from database import get_session
from models import User

app = FastAPI()

@app.get("/hello")
def hello():
    return {"Hello": "World"}

@app.get("/users/", response_model=list[User])
async def read_users(session: AsyncSession = Depends(get_session)):
    results = await session.execute(select(User))
    users = results.scalars().all()
    return users

@app.get("/users/{user_id}",response_model=User)
async def who(user_id: int,session:AsyncSession=Depends(AsyncSession)):
    print(id)
    user = await session.get(User,user_id)
    print(user)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/enable/users", response_model=list[User])
async def enable(session: AsyncSession = Depends(get_session)):
    sql = text('select * from sys_user where status >= :status')
    results = await session.execute(sql, {"status":1})
    users = results.mappings().all()
    return users

@app.post("/update/users", response_model=list[User])
async def update_users(user: updateUser.UserUpdateInput,
                       session: AsyncSession = Depends(get_session)):
    json_str = user.model_dump_json(indent=2)
    print("入参："+json_str)
    results = await session.execute(select(User).where(User.id == user.id))
    print(results)
    users = results.scalars().all()
    if not users:
        raise HTTPException(
            status_code=200,
            detail=f"用户不存在"
        )

    return users
