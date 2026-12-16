from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from typing import Optional

from models import Book
from database import SessionLocal, get_db
from schema import BookSchema, BookResponseSchema

app = FastAPI()


def create_books():
    session = SessionLocal()

    book1 = Book(title="The Little Prince", author="Antoine de Saint-Exupery", is_available=False, page_count=200)
    book2 = Book(title="Pride and Prejudice", author="Jane Austen", page_count=250)
    book3 = Book(title="1984", author="George Orwell", page_count=329)
    book4 = Book(title="The Hobbit", author="J. R. R. Tolkien", is_available=False, page_count=280)
    book5 = Book(title="To Kill a Mockingbird", author="Harper Lee", page_count=218)

    session.add_all([book1, book2, book3, book4, book5])

    session.commit()
    session.close()

@app.get("/books", response_model=BookResponseSchema)
def get_books(available: Optional[bool] = None, db: Session = Depends(get_db)):
    stmt = select(Book).order_by(Book.id)

    if available is not None:
        stmt = stmt.where(Book.is_available == available)

    result = db.scalars(stmt).all()

    return {
        "books": result
    }


@app.get("/books/{book_id}", response_model=BookSchema)
def get_book(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalars(stmt).first()

    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    return book


if __name__ == "__main__":
    create_books()