#print hello world
from fastapi import FastAPI
import uvicorn
app = FastAPI()
@app.get("/")
def hello():
    return {"message" : "Hello World"}
if __name__ == "__main__": #front-end display
     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)