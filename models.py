# # models.py
# from sqlalchemy import Column, Integer, String, Text
# from database import Base

# class Interview(Base):
#     __tablename__ = "interviews"

#     id = Column(Integer, primary_key=True, index=True)
#     role = Column(String, index=True)
#     field = Column(String, index=True)
#     question = Column(Text)
#     answer = Column(Text)
#     evaluation = Column(Text)

# models.py
from sqlalchemy import Column, Integer, String, Text
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

class Interview(Base):
    __tablename__ = "interviews"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    role = Column(String, index=True)
    field = Column(String, index=True)
    question = Column(Text)
    answer = Column(Text)
    evaluation = Column(Text)