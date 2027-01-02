from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import CheckConstraint, ForeignKey, Index, Numeric, String, UniqueConstraint, func, text
from sqlalchemy.orm import Mapped, mapped_column
from app.db.session import Base

Money = Numeric(12, 2)

def fk(target: str):
    return mapped_column(ForeignKey(target, ondelete="RESTRICT"), index=True)

class Row:
    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

class User(Row, Base):
    __tablename__ = "users"
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), default="landlord")
    is_active: Mapped[bool] = mapped_column(default=True)

class Property(Row, Base):
    __tablename__ = "properties"
    owner_id: Mapped[int] = fk("users.id")
    name: Mapped[str] = mapped_column(String(120))
    address: Mapped[str] = mapped_column(String(255))

class Unit(Row, Base):
    __tablename__ = "units"
    __table_args__ = (UniqueConstraint("property_id", "label"),)
    property_id: Mapped[int] = fk("properties.id")
    label: Mapped[str] = mapped_column(String(40))

class Tenant(Row, Base):
    __tablename__ = "tenants"
    owner_id: Mapped[int] = fk("users.id")
    full_name: Mapped[str] = mapped_column(String(120))
    phone: Mapped[str] = mapped_column(String(30))

class Lease(Row, Base):
    __tablename__ = "leases"
    __table_args__ = (
        CheckConstraint("monthly_rent > 0"),
        CheckConstraint("due_day BETWEEN 1 AND 28"),
        Index("one_active_lease_per_unit", "unit_id", unique=True,
              postgresql_where=text("end_date IS NULL"), sqlite_where=text("end_date IS NULL")),
    )
    unit_id: Mapped[int] = fk("units.id")
    tenant_id: Mapped[int] = fk("tenants.id")
    monthly_rent: Mapped[Decimal] = mapped_column(Money)
    due_day: Mapped[int]
    start_date: Mapped[date]
    end_date: Mapped[date | None]

class RentCharge(Row, Base):
    __tablename__ = "rent_charges"
    __table_args__ = (UniqueConstraint("lease_id", "period"), CheckConstraint("amount > 0"))
    lease_id: Mapped[int] = fk("leases.id")
    period: Mapped[date]  # first day of the month
    due_date: Mapped[date]
    amount: Mapped[Decimal] = mapped_column(Money)

class Payment(Row, Base):
    __tablename__ = "payments"
    __table_args__ = (UniqueConstraint("owner_id", "reference"), CheckConstraint("amount > 0"))
    owner_id: Mapped[int] = fk("users.id")
    charge_id: Mapped[int] = fk("rent_charges.id")
    amount: Mapped[Decimal] = mapped_column(Money)
    reference: Mapped[str] = mapped_column(String(80))
    paid_on: Mapped[date]

class MaintenanceRequest(Row, Base):
    __tablename__ = "maintenance_requests"
    unit_id: Mapped[int] = fk("units.id")
    description: Mapped[str] = mapped_column(String(2000))
    status: Mapped[str] = mapped_column(String(20), default="open")

class AuditLog(Row, Base):
    __tablename__ = "audit_logs"
    user_id: Mapped[int] = fk("users.id")
    action: Mapped[str] = mapped_column(String(60))
    entity_id: Mapped[int]
