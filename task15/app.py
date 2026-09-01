#Session, Jinja2, Admin, Pagination, User session, RBAC, MongoDB
from fastapi import (
    FastAPI,
    Request,
    Form,
    Depends
)

from fastapi.responses import (
    HTMLResponse,
    RedirectResponse
)

from fastapi.templating import Jinja2Templates

from fastapi.staticfiles import StaticFiles

from starlette.middleware.sessions import SessionMiddleware

from database import users_collection

from auth import (
    get_current_user,
    require_admin
)


app = FastAPI(
    title="FastAPI Advanced Features"
)


# ------------------------------------------------
# SESSION
# ------------------------------------------------

app.add_middleware(
    SessionMiddleware,
    secret_key="my-secret-key"
)


# ------------------------------------------------
# JINJA2
# ------------------------------------------------

templates = Jinja2Templates(
    directory="templates"
)


# ------------------------------------------------
# STATIC FILES
# ------------------------------------------------

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# ------------------------------------------------
# HOME PAGE
# ------------------------------------------------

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


# ------------------------------------------------
# LOGIN PAGE
# ------------------------------------------------

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request
        }
    )


# ------------------------------------------------
# LOGIN
# ------------------------------------------------

@app.post("/login")
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):

    # Find user in MongoDB
    user = users_collection.find_one(
        {
            "username": username,
            "password": password
        }
    )

    if not user:

        return HTMLResponse(
            "Invalid username or password",
            status_code=401
        )

    # Store user information in session
    request.session["username"] = username
    request.session["role"] = user["role"]

    return RedirectResponse(
        url="/",
        status_code=303
    )


# ------------------------------------------------
# LOGOUT
# ------------------------------------------------

@app.get("/logout")
async def logout(request: Request):

    request.session.clear()

    return RedirectResponse(
        url="/login",
        status_code=303
    )


# ------------------------------------------------
# USER PROFILE
# ------------------------------------------------

@app.get("/profile")
async def profile(
    username: str = Depends(get_current_user)
):

    return {
        "message": "Welcome to your profile",
        "username": username
    }


# ------------------------------------------------
# ADMIN PAGE - RBAC
# ------------------------------------------------

@app.get("/admin")
async def admin(
    admin: bool = Depends(require_admin)
):

    return {
        "message": "Welcome Admin",
        "access": "Granted"
    }


# ------------------------------------------------
# PAGINATION
# ------------------------------------------------

@app.get("/users")
async def get_users(
    page: int = 1,
    limit: int = 5
):

    skip = (page - 1) * limit

    users = list(
        users_collection.find(
            {},
            {
                "_id": 0,
                "password": 0
            }
        )
        .skip(skip)
        .limit(limit)
    )

    return {
        "page": page,
        "limit": limit,
        "users": users
    }


# ------------------------------------------------
# CREATE USER
# ------------------------------------------------

@app.post("/users")
async def create_user(
    username: str,
    password: str,
    role: str = "user"
):

    user = {
        "username": username,
        "password": password,
        "role": role
    }

    users_collection.insert_one(user)

    return {
        "message": "User created successfully",
        "username": username,
        "role": role
    }