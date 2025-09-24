from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import db
from src.core.utils.db import BaseModel
import enum
from datetime import datetime, UTC
from src.core.models.sites_tags import sites_tags


class Tag(BaseModel):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(db.String(128), nullable=False, unique=False)
    slug: Mapped[str] = mapped_column(db.String(128), nullable=False, unique=True)

    created_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False,
    )

    # relación hacia Permission a través de la tabla role_permissions
    sites: Mapped[List["Site"]] = relationship(
        "Site", secondary=sites_tags, back_populates="tags"
    )
