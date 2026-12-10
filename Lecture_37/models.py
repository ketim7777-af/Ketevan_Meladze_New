from sqlalchemy import create_engine, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


engine = create_engine("postgresql+psycopg2://postgres:22589Zura@localhost:5432/books")


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    author: Mapped[str] = mapped_column(String(40), nullable=False)
    published_year: Mapped[int] = mapped_column(nullable=False)
    is_available: Mapped[bool] = mapped_column(default=True)
    page_count: Mapped[int] = mapped_column(nullable = True)
    isbn: Mapped[str] = mapped_column(String(20), unique=True, nullable = True)

    enrollments = relationship('Enrollment', back_populates='book')

class Reader(Base):
    __tablename__ = "readers"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(50), nullable=True)
    e_mail: Mapped[str] = mapped_column(String(40), nullable=True)

    enrollments = relationship('Enrollment', back_populates='reader')

class Enrollment (Base):
    __tablename__ = 'enrollments'

    id: Mapped[int] = mapped_column(primary_key=True)
    reader_id: Mapped[int] = mapped_column(ForeignKey('readers.id'))
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id'))

    reader = relationship('Reader', back_populates='enrollments')
    book = relationship("Book", back_populates="enrollments")

Base.metadata.create_all(engine)