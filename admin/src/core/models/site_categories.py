from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .sites import Site


class SiteCategory(BaseModel):
    __tablename__ = "site_categories"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(db.String(128), nullable=False, unique=True)

    sites: Mapped[list["Site"]] = relationship(back_populates="category")
