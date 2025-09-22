from core.utils.db import db
from sqlalchemy.orm import relationship

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.BigInteger, primary_key=True)
    

    email = db.Column(db.String(200), unique=True, nullable=False)
 

    username = db.Column(db.String(200), unique=True, nullable=False)
   

    password = db.Column(db.String(200), nullable=False)
    

    enabled = db.Column(db.Boolean, nullable=False, default=True)
   

    role_id = db.Column(db.BigInteger, db.ForeignKey("roles.id", ondelete="RESTRICT", onupdate="RESTRICT"))


    created_at = db.Column(db.DateTime, server_default=db.func.current_timestamp(), nullable=False)
    

    updated_at = db.Column(db.DateTime, server_default=db.func.current_timestamp(), nullable=False)

    # Relación con Role
    role = relationship("Role", back_populates="users")
   
# verificar si el usuario es administrador 
@property
def is_admin(self):
    return self.role and self.role.name == "admin" 