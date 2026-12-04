"""Global site-wide settings.

Stage 2 single row for navbar, footer, and contact page.
"""

from typing import Optional

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    ForeignKey,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, TimestampMixin


class SiteSettings(TimestampMixin, Base):
    """One row of editable site-wide settings."""

    __tablename__ = "site_settings"

    # Fixed singleton row; no auto-increment
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)

    # --- Identity ---
    # Full public organisation name
    site_name: Mapped[str] = mapped_column(String(200))
    # Short name used in the navbar
    site_short_name: Mapped[str] = mapped_column(String(100))
    # Footer description shown under the logo
    tagline: Mapped[str] = mapped_column(Text)

    # --- Contact details ---
    contact_email: Mapped[str] = mapped_column(String(255))
    contact_phone_primary: Mapped[str] = mapped_column(String(50))
    # Optional second number for the contact page
    contact_phone_secondary: Mapped[Optional[str]] = mapped_column(String(50))
    address_line_1: Mapped[str] = mapped_column(String(255))
    # Optional second address line
    address_line_2: Mapped[Optional[str]] = mapped_column(String(255))

    # --- Media ---
    # Optional logo image; deleting it clears the link
    logo_media_id: Mapped[Optional[int]] = mapped_column(
        BigInteger,
        ForeignKey("media.id", ondelete="SET NULL"),
        index=True,
    )
    # Optional browser-tab icon
    favicon_media_id: Mapped[Optional[int]] = mapped_column(
        BigInteger,
        ForeignKey("media.id", ondelete="SET NULL"),
        index=True,
    )

    # --- Validation rules ---
    __table_args__ = (
        CheckConstraint("id = 1", name="singleton_row"),
    )
