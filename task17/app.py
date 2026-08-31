#JWT Authentication – Creating and verifying JWT tokens, protected routes, token expiry/refresh.
from fastapi import (
    FastAPI,
    Depends,
    HTTPException
)

from fastapi.security import OAuth2PasswordRequestForm

from models import User, Token

from auth import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    verify_token,
    get_current_user
)


app = FastAPI(
    title="FastAPI JWT Authentication"
)


# ----------------------------------------
# Temporary Database
# ----------------------------------------

fake_users_db = {}


# ----------------------------------------
# Home
# ----------------------------------------

@app.get("/")
def home():

    return {
        "message": "FastAPI JWT Authentication"
    }


# ----------------------------------------
# Register
# ----------------------------------------

@app.post("/register")
def register(user: User):

    if user.username in fake_users_db:

        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    hashed_password = hash_password(
        user.password
    )

    fake_users_db[user.username] = {
        "username": user.username,
        "password": hashed_password
    }

    return {
        "message": "User registered successfully"
    }


# ----------------------------------------
# Login
# ----------------------------------------

@app.post(
    "/login",
    response_model=Token
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    username = form_data.username

    password = form_data.password

    user = fake_users_db.get(username)

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )

    if not verify_password(
        password,
        user["password"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )

    # Create tokens
    access_token = create_access_token(
        username
    )

    refresh_token = create_refresh_token(
        username
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


# ----------------------------------------
# Protected Route
# ----------------------------------------

@app.get("/profile")
def profile(
    username: str = Depends(get_current_user)
):

    return {
        "message": "Protected profile",
        "username": username
    }


# ----------------------------------------
# Protected Dashboard
# ----------------------------------------

@app.get("/dashboard")
def dashboard(
    username: str = Depends(get_current_user)
):

    return {
        "message": f"Welcome {username}",
        "dashboard": "Protected content"
    }


# ----------------------------------------
# Refresh Access Token
# ----------------------------------------

@app.post("/refresh")
def refresh_access_token(
    refresh_token: str
):

    username = verify_token(
        refresh_token,
        "refresh"
    )

    new_access_token = create_access_token(
        username
    )

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }