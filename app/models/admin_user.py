"""Admin accounts for future authentication and authorisation.

Stage 2 table; passwords are stored as hashes, never plain text.
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, CheckConstraint, DateTime, String, true
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, IdMixin, TimestampMixin


class AdminUser(IdMixin, TimestampMixin, Base):
    """One admin account with a role and an enabled/disabled state."""

    __tablename__ = "admin_users"

    # --- Login identity ---
    # Stored lowercase; UNIQUE prevents duplicate accounts.
    email: Mapped[str] = mapped_column(String(255), unique=True)
    # Hash only; the hashing library is chosen when auth is built.
    password_hash: Mapped[str] = mapped_column(String(255))
    # Friendly name shown in the admin interface; cannot be empty.
    display_name: Mapped[str] = mapped_column(String(100))
    # superadmin, editor, or viewer; no silent privilege default.
    role: Mapped[str] = mapped_column(String(20))

    # --- Account state ---
    # Disabled accounts stay in the table so audit history survives.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        server_default=true(),
        nullable=False,
    )
    # Updated by the future login flow; null means never signed in.
    last_login_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
    )

    # --- Validation rules ---
    __table_args__ = (
        CheckConstraint(
            "role IN ('superadmin', 'editor', 'viewer')",
            name="role_valid",
        ),
        CheckConstraint(
            "email = lower(email)",
            name="email_lowercase",
        ),
        CheckConstraint(
            "length(trim(display_name)) > 0",
            name="display_name_not_empty",
        ),
    )
