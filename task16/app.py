#OAuth2 and Password Authentication – OAuth2PasswordBearer, password hashing with passlib, login flow basics.
from fastapi import FastAPI, Depends, HTTPException

from fastapi.security import OAuth2PasswordRequestForm

from models import User, UserResponse

from auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user
)


app = FastAPI(
    title="FastAPI OAuth2 Password Authentication"
)


# --------------------------------
# Temporary User Database
# --------------------------------

fake_users_db = {}


# --------------------------------
# Home
# --------------------------------

@app.get("/")
def home():

    return {
        "message": "FastAPI OAuth2 Authentication"
    }


# --------------------------------
# Register User
# --------------------------------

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


# --------------------------------
# Login
# --------------------------------

@app.post("/login")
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

    access_token = create_access_token(
        username
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# --------------------------------
# Protected Profile
# --------------------------------

@app.get(
    "/profile",
    response_model=UserResponse
)
def profile(
    username: str = Depends(get_current_user)
):

    return {
        "username": username
    }


# --------------------------------
# Protected Dashboard
# --------------------------------

@app.get("/dashboard")
def dashboard(
    username: str = Depends(get_current_user)
):

    return {
        "message": f"Welcome {username}",
        "dashboard": "Protected dashboard"
    }