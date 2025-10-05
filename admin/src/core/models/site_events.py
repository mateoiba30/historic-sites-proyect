import enum
from typing import TYPE_CHECKING
from datetime import datetime, UTC
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .sites import Site
    from .users import User


class SiteEventTypes(enum.Enum):
    CREATE = "Create"
    UPDATE = "Update"
    DELETE = "Delete"
    CHANGE_STATE = "Change_State"
    CHANGE_TAGS = "Change_Tags"
    CHANGE_IMAGES = "Change_Images"


class SiteEvent(BaseModel):
    __tablename__ = "site_events"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    site_id: Mapped[int] = mapped_column(db.ForeignKey("sites.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(db.ForeignKey("users.id"), nullable=False)
    event_type: Mapped[SiteEventTypes] = mapped_column(
        db.Enum(SiteEventTypes, name="site_event_types"), nullable=False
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

    # Este campo no deberia ser necesario si es que es solo de lectura. Pero lo dejamos por si en algum momento hay modificaciones al historial
    is_active: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=True)
    # Relaciones:
    site: Mapped["Site"] = relationship(back_populates="events")
    user: Mapped["User"] = relationship(back_populates="events")
