#forms and file upload

from fastapi import (
    FastAPI,
    Request,
    Form,
    File,
    UploadFile
)

from fastapi.responses import HTMLResponse

from fastapi.templating import Jinja2Templates

import os


app = FastAPI(
    title="FastAPI Forms and File Uploads"
)


# ----------------------------------------
# Templates
# ----------------------------------------

templates = Jinja2Templates(
    directory="templates"
)


# ----------------------------------------
# Upload Directory
# ----------------------------------------

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# ----------------------------------------
# Home Page
# ----------------------------------------

@app.get(
    "/",
    response_class=HTMLResponse
)
async def home(request: Request):

    return templates.TemplateResponse(
        "form.html",
        {
            "request": request
        }
    )


# ----------------------------------------
# FORM DATA
# ----------------------------------------

@app.post("/submit-form")
async def submit_form(
    name: str = Form(...),
    email: str = Form(...),
    department: str = Form(...)
):

    return {
        "message": "Form submitted successfully",
        "name": name,
        "email": email,
        "department": department
    }


# ----------------------------------------
# SINGLE FILE UPLOAD
# ----------------------------------------

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:

        buffer.write(
            await file.read()
        )

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "content_type": file.content_type,
        "location": file_path
    }


# ----------------------------------------
# FORM + FILE UPLOAD
# ----------------------------------------

@app.post("/submit-with-file")
async def submit_with_file(
    name: str = Form(...),
    email: str = Form(...),
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:

        buffer.write(
            await file.read()
        )

    return {
        "message": "Form and file submitted successfully",
        "name": name,
        "email": email,
        "filename": file.filename,
        "content_type": file.content_type
    }


# ----------------------------------------
# MULTIPLE FILE UPLOAD
# ----------------------------------------

@app.post("/upload-multiple")
async def upload_multiple_files(
    files: list[UploadFile] = File(...)
):

    uploaded_files = []

    for file in files:

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as buffer:

            buffer.write(
                await file.read()
            )

        uploaded_files.append({
            "filename": file.filename,
            "content_type": file.content_type
        })

    return {
        "message": "Files uploaded successfully",
        "files": uploaded_files
    }