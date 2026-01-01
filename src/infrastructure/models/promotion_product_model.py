import uuid
from sqlalchemy import Column, String, Integer, Boolean, Text, ForeignKey, DateTime, DECIMAL, Date
from sqlalchemy.dialects.postgresql import UUID
from infrastructure.databases.base import Base, TimestampMixin

class PromotionProductModel(Base):
    __tablename__ = "promotion_products"

    promotion_id = Column(UUID(as_uuid=True), ForeignKey("promotions.id"), primary_key=True)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), primary_key=True)
