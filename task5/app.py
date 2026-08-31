#Pydantic Models and Request Body
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Employee(BaseModel):
    name: str
    age: int
    salary: int

@app.get("/")
def read_root():
    return {"message": "Welcome to the Employee API"}

@app.post("/employee")
def create_employee(employee: Employee):
    return employee

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)