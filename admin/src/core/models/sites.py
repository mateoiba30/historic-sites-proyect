from typing import List
from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.db import BaseModel


class Site(BaseModel):
    __tablename__ = "sites"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)

    # Relaciones:
    events: Mapped[List["SiteEvent"]] = relationship(back_populates="site")
