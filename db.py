from sqlalchemy.orm import declarative_base, sessionmaker, Session
from sqlalchemy import Column, Integer, create_engine, String, Float

#URL:
DATABASE_URL = "sqlite:///students.db"
linesapce = "="*60

# Engine START
engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine, autoflush=False)

class StudentData(Base):
    __tablename__ ="students"

    id = Column(Integer, primary_key=True,index=True,autoincrement=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    cgpa = Column(Float, nullable=False)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()