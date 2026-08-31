from pydantic import BaseModel


class Student(BaseModel):

    name: str
    age: int
    department: str
    email: str


class StudentUpdate(BaseModel):

    name: str | None = None
    age: int | None = None
    department: str | None = None
    email: str | None = None