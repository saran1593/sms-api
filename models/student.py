from database.db import Base
from sqlalchemy import Integer, Column, String

class Student(Base): 
    __tablename__ = "students"
    
    id = Column(Integer, primary_key = True, autoincrement=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    age= Column(Integer)