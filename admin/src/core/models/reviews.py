import enum
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .sites import Site
    from .users import User


class ReviewStatus(enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class Review(BaseModel):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)

    site_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("sites.id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )

    user_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )

    rating: Mapped[int] = mapped_column(db.Integer, nullable=False)

    content: Mapped[str] = mapped_column(db.Text, nullable=False)

    status: Mapped[ReviewStatus] = mapped_column(
        db.Enum(ReviewStatus, name="review_status"),
        default=ReviewStatus.PENDING,
        nullable=False,
    )

    rejection_reason: Mapped[str | None] = mapped_column(db.String(200), nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False,
    )

    #
    # Relaciones:

    site: Mapped["Site"] = relationship("Site", back_populates="reviews")

    user: Mapped["User"] = relationship("User", back_populates="reviews")

    #
    # Propiedades:

    @property
    def is_approved(self):
        return self.status == ReviewStatus.APPROVED

    @property
    def is_pending(self):
        return self.status == ReviewStatus.PENDING

    @property
    def is_rejected(self):
        return self.status == ReviewStatus.REJECTED
