#reverser with jinja2
import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"result": ""}
    )

@app.post("/reverse")
def reverse(request: Request, text: str = Form(...)):
    result = text[::-1]
    return templates.TemplateResponse(
        request,
        "index.html",
        {"result": result}
    )

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)