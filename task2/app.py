#get and post
from fastapi import FastAPI
import uvicorn
app = FastAPI()
@app.get("/students") # read data
def student_name():
    return {"message" : "students name"}

@app.post("/students") # send data
def print_name(student : dict):
    return {
        "message" : "student_name_created", 
        "data" : student}
if __name__ == "__main__":
     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)