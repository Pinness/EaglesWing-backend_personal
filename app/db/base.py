"""Shared declarative base for all models.

Stage 1 foundation used by every file in app/models and alembic/env.py.
"""

from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Identity, MetaData, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# --- Constraint naming (stable names for Alembic) ---
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",                    # index
    "uq": "uq_%(table_name)s_%(column_0_name)s",      # unique rule
    "ck": "ck_%(table_name)s_%(constraint_name)s",    # check rule
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",                        # primary key
}


# --- Declarative base ---
class Base(DeclarativeBase):
    """Declarative parent for all mapped tables."""
    metadata = MetaData(naming_convention=NAMING_CONVENTION)


# --- Shared columns ---
class IdMixin:
    """Mixin = reusable column set for primary keys."""

    # Bigint: room for growth; database generates it
    id: Mapped[int] = mapped_column(BigInteger, Identity(), primary_key=True)


class TimestampMixin:
    """Mixin = reusable UTC timestamp columns."""

    # UTC; set by database clock on insert
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    # UTC; ORM refreshes it on update
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
