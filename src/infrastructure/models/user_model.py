import uuid
from sqlalchemy import Column, String, Integer, Boolean, Text, ForeignKey, DateTime, DECIMAL, Date
from sqlalchemy.dialects.postgresql import UUID
from infrastructure.databases.base import Base, TimestampMixin

class UserModel(Base, TimestampMixin):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)
    full_name = Column(String(100), nullable=False)
    avatar_url = Column(Text)
