import uuid
from sqlalchemy import Column, String, Integer, Boolean, Text, ForeignKey, DateTime, DECIMAL, Date
from sqlalchemy.dialects.postgresql import UUID
from infrastructure.databases.base import Base, TimestampMixin

class OrderModel(Base, TimestampMixin):
    __tablename__ = "orders"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"), nullable=False)
    branch_id = Column(UUID(as_uuid=True), ForeignKey("branches.id"), nullable=False)
    table_id = Column(UUID(as_uuid=True), ForeignKey("tables.id"), nullable=False)
    customer_id = Column(UUID(as_uuid=True), ForeignKey("customers.user_id"))

    status = Column(String(20), nullable=False)
    total_amount = Column(DECIMAL(12, 2), default=0)
    note = Column(Text)
