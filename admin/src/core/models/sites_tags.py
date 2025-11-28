from src.core.utils.db import BaseModel, db

sites_tags = db.Table(
    "sites_tags",
    BaseModel.metadata,
    db.Column("site_id", db.Integer, db.ForeignKey("sites.id"), primary_key=True),
    db.Column("tag_id", db.Integer, db.ForeignKey("tags.id"), primary_key=True),
)
