from pydantic import BaseModel
from typing import List, Optional


class BookBase(BaseModel):
    title: str
    genre: str


class BookCreate(BookBase):
    pass


class BookResponse(BookBase):
    id: int
    author_id: int

    class Config:
        from_attributes = True


class AuthorBase(BaseModel):
    name: str
    country: str


class AuthorCreate(AuthorBase):
    pass


class AuthorResponse(AuthorBase):
    id: int
    books: List[BookResponse] = []   # nested — shows all books by this author

    class Config:
        from_attributes = True