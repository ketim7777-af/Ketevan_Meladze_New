from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


engine = create_engine("postgresql+psycopg2://postgres:22589Zura@localhost:5432/books")


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    author: Mapped[str] = mapped_column(String, nullable=False)
    published_year: Mapped[int] = mapped_column(nullable=False)
    is_available: Mapped[bool] = mapped_column(default=True)


Session = sessionmaker(bind=engine)
session = Session()

# Base.metadata.create_all(engine)

# book1 = Book(title="The Little Prince", author="Antoine de Saint-Exupery", published_year=1943, is_available = False)
# book2 = Book(title="Pride and Prejudice", author="Jane Austen", published_year=1813)
# book3 = Book(title="1984", author="George Orwell", published_year=1949)
# book4 = Book(title="The Hobbit", author="J. R. R. Tolkien", published_year=1937, is_available = False)
# book5 = Book(title="To Kill a Mockingbird", author="Harper Lee", published_year=1960)

# new_books = [book1, book2, book3, book4, book5]

# session.add_all(new_books)
# session.commit()

# books = session.query(Book).all()

# for book in books:
#     print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Year: {book.published_year}, Available: {book.is_available}")


# available_books = session.query(Book).filter(Book.is_available == True).all()

# for book in available_books:
#     print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Year: {book.published_year}")



# books_by_author = session.query(Book).filter(Book.author == "George Orwell").all()

# for book in books_by_author:
#     print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Year: {book.published_year}")


# book_id = 2
# book = session.query(Book).filter(Book.id == book_id).first()
# book.is_available = False
# session.commit()
# print(f"Book '{book.title}' has been borrowed.")

book_id = 5
book = session.query(Book).filter(Book.id == book_id).first()

if book:
    session.delete(book)
    session.commit()
    print("Book deleted.")
else:
    print("Book not found.")

session.close()





