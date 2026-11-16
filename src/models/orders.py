from datetime import datetime
import enum

from sqlalchemy import (
    DECIMAL,
    ForeignKey,
    DateTime,
    Enum,
)
from sqlalchemy.orm import mapped_column, Mapped
from src.models.base import Base


class OrderStatusEnum(str, enum.Enum):
    PENDING = "Pending"
    PAID = "Paid"
    CANCELED = "Canceled"


class OrderModel(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE")
    )
    status: Mapped[OrderStatusEnum] = mapped_column(
        Enum(OrderStatusEnum),
        nullable=False,
        default=OrderStatusEnum.PENDING
    )
    total_amount: Mapped[float] = mapped_column(
        DECIMAL(10, 2), nullable=False, default=0
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow
    )


class OrderItemModel(Base):
    __tablename__ = "orders_items"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE")
    )
    movie_id: Mapped[int] = mapped_column(
        ForeignKey("movies.id", ondelete="CASCADE")
    )
    price_at_order: Mapped[float] = mapped_column(
        DECIMAL(10, 2), nullable=False, default=0
    )

