from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import Config
from infrastructure.databases.base import Base

# Lấy DATABASE_URI từ .env thông qua Config
DATABASE_URI = Config.DATABASE_URI

# Tạo engine PostgreSQL
engine = create_engine(
    DATABASE_URI,
    echo=True  # log SQL ra terminal cho dễ debug
)

# Session dùng cho repository
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def init_postgresql(app):
    """
    Hàm này sẽ được gọi khi Flask start
    -> ORM tự tạo table từ các model
    """
    Base.metadata.create_all(bind=engine)
