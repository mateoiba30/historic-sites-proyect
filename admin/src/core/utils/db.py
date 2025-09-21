from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_app(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()

    return db


def seed_db():
    from core.utils.seeder import seed_prueba

    print("Seeding database...")
    seed_prueba()

    print("Database seed completed!")
