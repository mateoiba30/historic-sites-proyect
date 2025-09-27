from os import getenv
from slugify import slugify

from src.core.utils.db import db
from src.core.models.tags import Tag


def generate_slug(name: str) -> str:
    return slugify(
        text=name,
        lowercase=True,
        separator="-",
        regex_pattern=r"[^a-z0-9]+",  # quedarse solo con letras y números
    )


def slug_exists(slug: str) -> bool:
    return db.session.query(Tag.id).filter_by(slug=slug).first() is not None


def name_exists(name: str) -> bool:
    return slug_exists(generate_slug(name))


def create_tag(name: str):
    db.session.add(Tag(
        name=name,
        slug=generate_slug(name)
    ))
    db.session.commit()

def update_tag(tag_id: int, name: str):
    tag = find_by_id(tag_id)

    if not tag:
        return None

    tag.name = name
    tag.slug = generate_slug(name)
    db.session.commit()
    return tag


def get_tags_filtered(name: str = "", order_by: str = "name:asc", page: int = 1):
    query = db.session.query(Tag)

    if name:
        query = query.filter(Tag.name.ilike(f"%{name}%"))

    if order_by:
        field, direction = order_by.split(":")
        column = getattr(Tag, field, Tag.name)
        query = query.order_by(getattr(column, direction, column.asc)())

    return query.paginate(page=page, per_page=int(getenv('PAGINATION_SIZE')))

def find_by_id(tag_id: int):
    return db.session.query(Tag).filter_by(id=tag_id).first()