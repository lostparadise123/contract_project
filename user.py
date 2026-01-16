from sqlalchemy import Column, String, Enum
from core.database import Base
import uuid

class User(Base):
    __tablename__ = "users"

    user_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    role = Column(Enum("Admin", "PM", "Legal", "Developer", "Viewer", name="user_roles"))
    password_hash = Column(String, nullable=False)
