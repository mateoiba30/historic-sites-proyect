from flask import current_app

from src.core.models.provinces import Province
from src.core.utils.db import db


def get_provinces_name_asc():
    return db.session.query(Province).order_by(Province.name).all()


def get_provinces_name_asc_paginated(page: int = 1, per_page: int = 10):
    return (
        db.session.query(Province)
        .order_by(Province.name)
        .paginate(
            page=page,
            per_page=per_page or current_app.config.get("PAGINATION_SIZE", 24),
        )
    )
