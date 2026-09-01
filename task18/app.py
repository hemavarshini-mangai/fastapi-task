#Cookies and Sessions (Basics) – Setting/reading cookies, simple session-based login, logout handling.
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware


app = FastAPI(
    title="FastAPI Cookies and Sessions"
)


# ---------------------------------------
# SESSION MIDDLEWARE
# ---------------------------------------

app.add_middleware(
    SessionMiddleware,
    secret_key="my-secret-key"
)


# ---------------------------------------
# JINJA2 TEMPLATES
# ---------------------------------------

templates = Jinja2Templates(
    directory="templates"
)


# ---------------------------------------
# HOME PAGE
# ---------------------------------------

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    username = request.session.get("username")

    return templates.TemplateResponse(
        "home.html",
        {
            "request": request,
            "username": username
        }
    )


# ---------------------------------------
# LOGIN PAGE
# ---------------------------------------

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request
        }
    )


# ---------------------------------------
# SESSION-BASED LOGIN
# ---------------------------------------

@app.post("/login")
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):

    # Simple credentials for demonstration
    if username == "admin" and password == "1234":

        # Store username in session
        request.session["username"] = username

        return RedirectResponse(
            url="/",
            status_code=303
        )

    return HTMLResponse(
        "Invalid username or password",
        status_code=401
    )


# ---------------------------------------
# LOGOUT
# ---------------------------------------

@app.get("/logout")
async def logout(request: Request):

    # Remove all session data
    request.session.clear()

    return RedirectResponse(
        url="/login",
        status_code=303
    )


# ---------------------------------------
# SET COOKIE
# ---------------------------------------

@app.get("/set-cookie")
async def set_cookie():

    response = {
        "message": "Cookie will be set"
    }

    return response


# ---------------------------------------
# SET COOKIE - ACTUAL IMPLEMENTATION
# ---------------------------------------

@app.get("/create-cookie")
async def create_cookie():

    response = RedirectResponse(
        url="/read-cookie",
        status_code=303
    )

    response.set_cookie(
        key="username",
        value="Hema",
        max_age=3600
    )

    return response


# ---------------------------------------
# READ COOKIE
# ---------------------------------------

@app.get("/read-cookie")
async def read_cookie(request: Request):

    username = request.cookies.get("username")

    if username:

        return {
            "message": "Cookie found",
            "username": username
        }

    return {
        "message": "Cookie not found"
    }


# ---------------------------------------
# DELETE COOKIE
# ---------------------------------------

@app.get("/delete-cookie")
async def delete_cookie():

    response = RedirectResponse(
        url="/read-cookie",
        status_code=303
    )

    response.delete_cookie(
        key="username"
    )

    return response


# ---------------------------------------
# PROTECTED PAGE
# ---------------------------------------

@app.get("/profile")
async def profile(request: Request):

    username = request.session.get("username")

    if not username:

        return RedirectResponse(
            url="/login",
            status_code=303
        )

    return {
        "message": "This is a protected profile",
        "username": username
    }