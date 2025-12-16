import sqlalchemy as sa
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from src.config.config import Config

engine = sa.create_engine(Config.DATABASE_URI, echo=True)

Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()