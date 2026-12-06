from models.base import Base
from sqlalchemy import Column, TEXT, VARCHAR, LargeBinary


class User(Base):
    __tablename__ = "Users",

    id = Column(TEXT , primary_key=True)
    name = Column(VARCHAR(100))
    email = Column(VARCHAR(100))
    password = Column(LargeBinary)