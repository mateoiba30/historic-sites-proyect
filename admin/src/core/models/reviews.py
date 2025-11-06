from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.core.utils.db import db
import enum


class ReviewStatus(enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class Review(db.Model):
    __tablename__ = 'reviews'

    id = Column(Integer, primary_key=True)
    site_id = Column(Integer, ForeignKey('sites.id'), nullable=False)
    user_email = Column(String(200), nullable=False)
    rating = Column(Integer, nullable=False)  # 1-5 stars
    content = Column(Text, nullable=False)
    status = Column(Enum(ReviewStatus), default=ReviewStatus.PENDING, nullable=False)
    rejection_reason = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    site = relationship("Site", back_populates="reviews")

    def __repr__(self):
        return f'<Review {self.id}: {self.user_email} - {self.rating} stars>'

    @property
    def is_approved(self):
        return self.status == ReviewStatus.APPROVED

    @property
    def is_pending(self):
        return self.status == ReviewStatus.PENDING

    @property
    def is_rejected(self):
        return self.status == ReviewStatus.REJECTED
