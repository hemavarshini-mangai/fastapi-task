from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from jose import jwt, JWTError

from passlib.context import CryptContext


# ----------------------------------------
# JWT Configuration
# ----------------------------------------

SECRET_KEY = "my-super-secret-key"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 15

REFRESH_TOKEN_EXPIRE_DAYS = 7


# ----------------------------------------
# Password Hashing
# ----------------------------------------

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str):

    return pwd_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
):

    return pwd_context.verify(
        plain_password,
        hashed_password
    )


# ----------------------------------------
# OAuth2
# ----------------------------------------

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


# ----------------------------------------
# Create Access Token
# ----------------------------------------

def create_access_token(username: str):

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": username,
        "type": "access",
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# ----------------------------------------
# Create Refresh Token
# ----------------------------------------

def create_refresh_token(username: str):

    expire = datetime.now(timezone.utc) + timedelta(
        days=REFRESH_TOKEN_EXPIRE_DAYS
    )

    payload = {
        "sub": username,
        "type": "refresh",
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# ----------------------------------------
# Verify Token
# ----------------------------------------

def verify_token(
    token: str,
    expected_type: str
):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={
            "WWW-Authenticate": "Bearer"
        }
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        token_type = payload.get("type")

        if username is None:
            raise credentials_exception

        if token_type != expected_type:
            raise credentials_exception

        return username

    except JWTError:

        raise credentials_exception


# ----------------------------------------
# Get Current User
# ----------------------------------------

def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    return verify_token(
        token,
        "access"
    )