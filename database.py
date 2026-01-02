from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


db_url="postgresql://postgres:12345678@localhost:5432/firstapp"
# connect to database
engine = create_engine(db_url)
# create a session for the DB
session = sessionmaker(autocommit=False,autoflush=False,bind=engine)