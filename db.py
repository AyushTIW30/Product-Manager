from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:Ayushtiwari30%40@localhost:5433/Ayush"
engine = create_engine(db_url)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)