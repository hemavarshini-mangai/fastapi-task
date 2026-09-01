#path and query parameter
from fastapi import FastAPI
import uvicorn
app = FastAPI()

@app.get("/employee/{employee_id}") # path parameter
def get_employee(employee_id : int):
    return {"employee_id" : employee_id}

@app.get("/department") # query parameter
def list_department(department : str | None = "IT", limit: int = 10):
     return {"department" : department, "limit" : limit}

if __name__ == "__main__":
     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)