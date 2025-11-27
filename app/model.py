from sqlalchemy import (create_engine, Column, Integer, String,
                        and_, NUMERIC, or_, Boolean, TEXT)
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///database.db",
                       echo=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
db = SessionLocal()
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
class User(Base):
    __tablename__ = "contact"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    email = Column(String)
    subject = Column(String)
    text = Column(String)
class User2(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    confirm_password = Column(String, nullable=False)
    generate_code = Column(String)
    is_active = Column(Boolean, default=False)


class Blog(Base):
    __tablename__ = "blog"
    id = Column(Integer, primary_key=True, autoincrement=True)
    image = Column(String, nullable=False)
    title = Column(String, nullable=False)
    text = Column(TEXT, nullable=False)




Base.metadata.create_all(engine)


