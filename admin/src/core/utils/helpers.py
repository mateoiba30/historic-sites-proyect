def convert_users_to_dict(users):
    if not users:
        return []

    # Convertir objetos User a diccionarios con solo los campos necesarios
    users_dict = []
    for user in users:
        user_dict = {
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "is_active": user.is_active,
            "role_id": user.role_id,
        }
        users_dict.append(user_dict)

    return users_dict
