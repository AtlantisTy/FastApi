from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

# 1. 配置数据库 URL
# 格式: mysql+异步驱动://用户名:密码@主机:端口/数据库名
DB_USER = "root"
DB_PASSWORD = "123456"  # 替换为你的密码
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "veggie_db"

# 注意：驱动名可以是 asyncmy 或 aiomysql
DATABASE_URL = f"mysql+asyncmy://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"

# 2. 创建异步引擎
# echo=True 会在控制台打印生成的 SQL 语句，方便调试
engine = create_async_engine(DATABASE_URL, echo=True, pool_pre_ping=True)

# 3. 创建异步会话工厂
async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# 4. 依赖注入函数 (供 FastAPI 路由使用)
async def get_session() -> AsyncSession:
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()