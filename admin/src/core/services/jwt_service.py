from datetime import timedelta

from flask_jwt_extended import create_access_token

from src.core.models.users import User

def create_user_access_token(user: User):
    return create_access_token(
        identity=user.id,
        additional_claims={
            "role": user.role.name,
        },
        expires_delta=timedelta(hours=1)
    )
