#Error Handling with HTTPException
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn

app = FastAPI()

@app.exception_handler(ValueError)
async def value_exception_handler(request: Request, exc: ValueError): #exc contains actual error
    return JSONResponse(status_code=400, content={"detail": str(exc)}) #400-client side error

@app.get("/check/{age}")
def check_age(age: int):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return {"age": age}

if __name__ == "__main__":
     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)