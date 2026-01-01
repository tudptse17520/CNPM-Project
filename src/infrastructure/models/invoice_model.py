import uuid
from sqlalchemy import Column, String, Integer, Boolean, Text, ForeignKey, DateTime, DECIMAL, Date
from sqlalchemy.dialects.postgresql import UUID
from infrastructure.databases.base import Base, TimestampMixin

class InvoiceModel(Base):
    __tablename__ = "invoices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"), nullable=False)
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"), nullable=False)

    final_amount = Column(DECIMAL(12, 2), nullable=False)
    tax_amount = Column(DECIMAL(12, 2), default=0)
    discount_amount = Column(DECIMAL(12, 2), default=0)

    payment_method = Column(String(20), nullable=False)
    payment_status = Column(String(20), nullable=False)
    issued_at = Column(DateTime, nullable=False)
