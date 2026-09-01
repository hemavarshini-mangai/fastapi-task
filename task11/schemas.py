from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    age: int
    grade: str

class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True   # (was orm_mode in Pydantic v1)