from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

url_database = ""

engine=create_engine(url_database)

sessionlocal =sessionmaker(autoflush=False,autocommit=False,bind=engine)

base = declarative_base()

def get_db():
    db=sessionlocal
    try:
        yield db
    finally:
        db.close()









