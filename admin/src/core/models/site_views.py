from typing import TYPE_CHECKING
from datetime import datetime, UTC
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .sites import Site


class SiteView(BaseModel):
    __tablename__ = "site_views"

    fingerprint: Mapped[str] = mapped_column(db.String(255), primary_key=True)
    site_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("sites.id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False,
    )

    # Relación:
    site: Mapped["Site"] = relationship("Site", back_populates="views")
