from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

engine = create_engine('postgresql://postgres:123@localhost/blog')

Session = sessionmaker(bind=engine)
Base = declarative_base()