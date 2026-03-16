from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey, UniqueConstraint
from utils.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String)


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    author = Column(String)
    genre = Column(String)
    available = Column(Boolean, default=True)

    __table_args__ = (
        UniqueConstraint('title','author', name='unique_book'),
    )


class BorrowRecord(Base):
    __tablename__ = "borrow_records"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    book_id = Column(Integer, ForeignKey("books.id"))
    borrow_date = Column(Date)
    due_date = Column(Date)
    returned = Column(Boolean, default=False)