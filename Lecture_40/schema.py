from pydantic import BaseModel, ConfigDict


class BookSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    is_available: bool
    page_count: int


class BookResponseSchema(BaseModel):
    books: list[BookSchema]