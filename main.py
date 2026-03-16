from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from utils.database import SessionLocal, engine, Base, get_db
import crud, schemas, models
from utils.dependencies import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management System")

@app.post("/login")
def login(data: schemas.Login, db: Session = Depends(get_db)):
    return crud.login_user(db, data.email, data.password)

@app.post("/register")
def user_register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.post("/books")
def create_book(
        book: schemas.BookCreate,
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    if current_user["role"] != "librarian":
        raise HTTPException(403, "Only librarian can add books")

    return crud.create_book(db, book)


@app.get("/books")
def get_books(db: Session = Depends(get_db)):
    return db.query(models.Book).all()


@app.get("/search")
def search_book(title: str = None, author: str = None, genre: str = None,
                db: Session = Depends(get_db)):

    query = db.query(models.Book)

    if title:
        query = query.filter(models.Book.title.ilike(f"%{title}%"))
    if author:
        query = query.filter(models.Book.author.ilike(f"%{author}%"))
    if genre:
        query = query.filter(models.Book.genre.ilike(f"%{genre}%"))

    return query.all()


@app.post("/borrow")
def borrow(
        data: schemas.BorrowBook,
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    if current_user["role"] != "user":
        raise HTTPException(403, "Only users can borrow")

    return crud.borrow_book(db, data.user_id, data.book_id)


@app.post("/return/{book_id}")
def return_book(book_id: int, db: Session = Depends(get_db)):
    return crud.return_book(db, book_id)