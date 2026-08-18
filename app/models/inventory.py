from datetime import datetime

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Inventory(Base):
    __tablename__ = "inventory"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        unique=True,
        nullable=False,
        index=True
    )

    current_stock: Mapped[int] = mapped_column(
        nullable=False,
        default=0
    )

    minimum_stock_level: Mapped[int] = mapped_column(
        nullable=False,
        default=10
    )

    maximum_stock_level: Mapped[int] = mapped_column(
        nullable=False,
        default=100
    )

    last_updated: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )