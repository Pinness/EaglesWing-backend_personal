"""Media metadata for images, videos, and documents.

Stage 2 table; bytes live in object storage, not PostgreSQL.
"""

from typing import Optional

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    ForeignKey,
    Integer,
    String,
    Text,
    false,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, IdMixin, TimestampMixin


class Media(IdMixin, TimestampMixin, Base):
    """One row per stored file; PostgreSQL keeps only its reference."""

    __tablename__ = "media"

    # --- Core file fields ---
    # Public or private object path; unique per file
    storage_key: Mapped[str] = mapped_column(String(512), unique=True)
    # image, video, or document
    media_type: Mapped[str] = mapped_column(String(20))
    # MIME type, e.g. image/jpeg
    mime_type: Mapped[str] = mapped_column(String(100))
    # Original upload name for admin reference
    original_filename: Mapped[Optional[str]] = mapped_column(String(255))
    # Size in bytes; used for limits and storage reports
    file_size_bytes: Mapped[int] = mapped_column(BigInteger)

    # --- Image and video fields ---
    # Pixel width for images and videos
    width: Mapped[Optional[int]] = mapped_column(Integer)
    # Pixel height for images and videos
    height: Mapped[Optional[int]] = mapped_column(Integer)
    # Video length in whole seconds
    duration_seconds: Mapped[Optional[int]] = mapped_column(Integer)
    # Required for images; screen-reader text
    alt_text: Mapped[Optional[str]] = mapped_column(Text)
    # Optional poster image for a video
    poster_media_id: Mapped[Optional[int]] = mapped_column(
        BigInteger,
        ForeignKey("media.id", ondelete="SET NULL"),
        index=True,
    )

    # --- Access ---
    # Private by default; public only when true
    is_public: Mapped[bool] = mapped_column(
        Boolean,
        server_default=false(),
        nullable=False,
    )

    # --- Validation rules ---
    __table_args__ = (
        CheckConstraint(
            "media_type IN ('image', 'video', 'document')",
            name="media_type_valid",
        ),
        CheckConstraint("file_size_bytes >= 0", name="file_size_non_negative"),
        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds >= 0",
            name="duration_non_negative",
        ),
        CheckConstraint("width IS NULL OR width > 0", name="width_positive"),
        CheckConstraint("height IS NULL OR height > 0", name="height_positive"),
        CheckConstraint(
            "media_type <> 'image' OR alt_text IS NOT NULL",
            name="image_requires_alt_text",
        ),
    )
