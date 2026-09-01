#text file upload with jinja2
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"other_key": "other_value"} )

@app.post("/upload")
async def upload(request: Request, file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8")

    return templates.TemplateResponse(
        request,
        "index.html",
        {"text": text}   # pass the extracted text as context, "key": "value" was just a placeholder
    )

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)

