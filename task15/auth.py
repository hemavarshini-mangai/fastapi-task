from fastapi import Request, HTTPException


def get_current_user(request: Request):

    username = request.session.get("username")

    if not username:
        raise HTTPException(
            status_code=401,
            detail="Please login first"
        )

    return username


def require_admin(request: Request):

    role = request.session.get("role")

    if role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return True