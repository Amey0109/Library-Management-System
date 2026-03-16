from sqlalchemy.orm import Session
from models import Book, BorrowRecord, User
from datetime import date, timedelta
from fastapi import HTTPException
from utils.hash import hash_password, verify_password
from utils.token import create_access_token


def login_user(db, email, password):

    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(400, "Invalid email")

    if not verify_password(password, user.password):
        raise HTTPException(400, "Invalid password")

    token = create_access_token(
        data={"user_id": user.id, "role": user.role}
    )

    return {"access_token": token, "token_type": "bearer"}

def create_user(db, user):

    existing = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing:
        raise HTTPException(400, "Email already registered")

    hashed_pwd = hash_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        password=hashed_pwd,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created"}

def create_book(db, book):

    existing = db.query(Book).filter(
        Book.title == book.title,
        Book.author == book.author
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Duplicate book")

    new_book = Book(**book.dict())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def borrow_book(db: Session, user_id, book_id):

    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(404, "Book not found")

    if not book.available:
        raise HTTPException(400, "Book not available")

    record = BorrowRecord(
        user_id=user_id,
        book_id=book_id,
        borrow_date=date.today(),
        due_date=date.today() + timedelta(days=7)
    )

    book.available = False

    db.add(record)
    db.commit()
    return {"message": "Book borrowed", "due_date": record.due_date}


def return_book(db: Session, book_id):

    record = db.query(BorrowRecord).filter(
        BorrowRecord.book_id == book_id,
        BorrowRecord.returned == False
    ).first()

    if not record:
        raise HTTPException(400, "No active borrow")

    record.returned = True
    book = db.query(Book).filter(Book.id == book_id).first()
    book.available = True

    db.commit()

    return {"message": "Book returned"}