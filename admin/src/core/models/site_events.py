import enum
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .sites import Site
    from .users import User


class SiteEventTypes(enum.Enum):
    CREATE = "Create"
    UPDATE = "Update"
    DELETE = "Delete"
    RESTORE = "Restore"
    CHANGE_NAME = "Change_Name"
    CHANGE_SHORT_DESCRIPTION = "Change_Short_Description"
    CHANGE_FULL_DESCRIPTION = "Change_Full_Description"
    CHANGE_CONSERVATION_STATUS = "Change_Conservation_Status"
    CHANGE_INAUGURATION_DATE = "Change_Inauguration_Date"
    CHANGE_CATEGORY = "Change_Category"
    CHANGE_CITY = "Change_City"
    CHANGE_PROVINCE = "Change_Province"
    CHANGE_VISIBLE = "Change_Visible"
    CHANGE_TAGS = "Change_Tags"
    CHANGE_IMAGES = "Change_Images"
    CHANGE_COORDINATES = "Change_Coordinates"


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
