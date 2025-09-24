import enum
from datetime import datetime, UTC
from sqlalchemy import BigInteger, ForeignKey, Enum, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import BaseModel


class SiteEventTypes(enum.Enum):
    CREATE = "Create"
    UPDATE = "Update"
    DELETE = "Delete"
    CHANGE_STATE = "Change_State"
    CHANGE_TAGS = "Change_Tags"
    CHANGE_IMAGES = "Change_Images"


class SiteEvent(BaseModel):
    __tablename__ = "site_events"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    site_id: Mapped[int] = mapped_column(ForeignKey("sites.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    event_type: Mapped[SiteEventTypes] = mapped_column(
        Enum(SiteEventTypes, name="site_event_types"),
        nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False
    )

    # Relaciones:
    site: Mapped["Site"] = relationship(back_populates="events")
    user: Mapped["User"] = relationship(back_populates="events")
