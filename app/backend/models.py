from datetime import datetime, timezone
from sqlalchemy import String, Integer, Float, Text, JSON, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


def utcnow():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String)
    name: Mapped[str] = mapped_column(String, default="User")
    role: Mapped[str] = mapped_column(String, default="user")
    initials: Mapped[str] = mapped_column(String, default="U")
    org: Mapped[str] = mapped_column(String, default="Aurora Industrial")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class Request(Base):
    __tablename__ = "requests"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    type: Mapped[str] = mapped_column(String)  # RFP | RFQ
    title: Mapped[str] = mapped_column(String)
    customer: Mapped[str] = mapped_column(String)
    customer_logo: Mapped[str] = mapped_column(String, default="")
    value: Mapped[float] = mapped_column(Float, default=0)
    currency: Mapped[str] = mapped_column(String, default="USD")
    received: Mapped[str] = mapped_column(String, default="")
    due: Mapped[str] = mapped_column(String, default="")
    due_in: Mapped[int] = mapped_column(Integer, default=0)
    stage: Mapped[str] = mapped_column(String, default="Discovery")
    stage_progress: Mapped[float] = mapped_column(Float, default=0)
    owner: Mapped[str] = mapped_column(String, default="")
    line_items_count: Mapped[int] = mapped_column(Integer, default=0)
    items_matched: Mapped[int] = mapped_column(Integer, default=0)
    items_blocked: Mapped[int] = mapped_column(Integer, default=0)
    risk: Mapped[str] = mapped_column(String, default="low")
    sla: Mapped[str] = mapped_column(String, default="on-track")
    tags: Mapped[list] = mapped_column(JSON, default=list)
    starred: Mapped[bool] = mapped_column(Boolean, default=False)
    outcome: Mapped[str] = mapped_column(String, default="open")  # open|won|lost|pending
    category: Mapped[str] = mapped_column(String, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class LineItem(Base):
    __tablename__ = "line_items"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    request_id: Mapped[str] = mapped_column(String, ForeignKey("requests.id", ondelete="CASCADE"), index=True)
    line_no: Mapped[int] = mapped_column(Integer)
    requested_sku: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text, default="")
    qty: Mapped[int] = mapped_column(Integer, default=0)
    matched_sku: Mapped[str] = mapped_column(String, default="")
    match_status: Mapped[str] = mapped_column(String, default="exact")
    on_hand: Mapped[dict] = mapped_column(JSON, default=dict)
    unit_cost: Mapped[float] = mapped_column(Float, nullable=True)
    list_price: Mapped[float] = mapped_column(Float, nullable=True)
    proposed_price: Mapped[float] = mapped_column(Float, nullable=True)
    margin: Mapped[float] = mapped_column(Float, nullable=True)
    lead: Mapped[str] = mapped_column(String, default="")
    flag: Mapped[str] = mapped_column(String, nullable=True)


class Approval(Base):
    __tablename__ = "approvals"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    request_id: Mapped[str] = mapped_column(String, ForeignKey("requests.id", ondelete="CASCADE"), unique=True)
    stage: Mapped[str] = mapped_column(String, default="")
    steps: Mapped[list] = mapped_column(JSON, default=list)


class SKU(Base):
    __tablename__ = "skus"
    id: Mapped[str] = mapped_column(String, primary_key=True) 
    label: Mapped[str] = mapped_column(String)
    type: Mapped[str] = mapped_column(String, default="part")
    stock: Mapped[int] = mapped_column(Integer, default=0)
    required: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String, default="ok")
    parent_id: Mapped[str] = mapped_column(String, nullable=True)
    supplier: Mapped[str] = mapped_column(String, default="")


class Document(Base):
    __tablename__ = "documents"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    type: Mapped[str] = mapped_column(String, default="")
    size: Mapped[str] = mapped_column(String, default="")
    owner: Mapped[str] = mapped_column(String, default="")
    updated: Mapped[str] = mapped_column(String, default="")
    access: Mapped[str] = mapped_column(String, default="Team")
    viewers: Mapped[int] = mapped_column(Integer, default=0)
    classification: Mapped[str] = mapped_column(String, default="Internal")


class Vendor(Base):
    __tablename__ = "vendors"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    category: Mapped[str] = mapped_column(String, default="")
    open_pos: Mapped[int] = mapped_column(Integer, nullable=True)
    on_time: Mapped[float] = mapped_column(Float, nullable=True)
    rating: Mapped[float] = mapped_column(Float, default=0)
    scope: Mapped[str] = mapped_column(String, default="")


class AuditLog(Base):
    __tablename__ = "audit_log"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    ts: Mapped[str] = mapped_column(String)
    actor: Mapped[str] = mapped_column(String)
    action: Mapped[str] = mapped_column(String)
    target: Mapped[str] = mapped_column(String)
    ctx: Mapped[str] = mapped_column(String, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow),

