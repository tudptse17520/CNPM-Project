import uuid
from sqlalchemy import Column, String, Integer, Boolean, Text, ForeignKey, DateTime, DECIMAL, Date
from sqlalchemy.dialects.postgresql import UUID
from infrastructure.databases.base import Base, TimestampMixin

class CustomerModel(Base):
    __tablename__ = "customers"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    phone_number = Column(String(20))
    loyalty_points = Column(Integer, default=0)
