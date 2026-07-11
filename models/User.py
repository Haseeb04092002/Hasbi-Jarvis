from sqlalchemy import *
from config.database import *


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=True)
    email = Column(String(200), nullable=True)
    phone = Column(String(100), nullable=True)