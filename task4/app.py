#Response Models and Status Codes
from fastapi import FastAPI, status
import uvicorn 

app = FastAPI()

@app.post("/products", status_code=status.HTTP_201_CREATED)#successful resource creation
def create_item(product: dict):
    return product

if __name__ == "__main__":
     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)