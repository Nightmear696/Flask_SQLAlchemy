from sqlalchemy import Column, Integer, String
from src.config import db

class Book(db.Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)
    pages = Column(Integer)