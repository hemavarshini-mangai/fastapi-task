from fastapi import Query, Header, HTTPException
from database import SessionLocal


# ---------- 1. Function-based dependency: DB session ----------
def get_db():
    db = SessionLocal()
    try:
        yield db          # "yield" = setup/teardown dependency (closes session after request)
    finally:
        db.close()


# ---------- 2. Function-based dependency: shared pagination params ----------
def pagination_params(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Max records to return"),
):
    return {"skip": skip, "limit": limit}


# ---------- 3. Class-based dependency: reusable, stateful, configurable ----------
class PaginationDep:
    """
    Class-based dependency — same idea as pagination_params(),
    but as a class so it can hold configuration (default_limit, max_limit)
    and be instantiated differently per-route if needed.
    """
    def __init__(self, default_limit: int = 10, max_limit: int = 100):
        self.default_limit = default_limit
        self.max_limit = max_limit

    def __call__(
        self,
        skip: int = Query(0, ge=0),
        limit: int = Query(None, ge=1),
    ):
        if limit is None:
            limit = self.default_limit
        if limit > self.max_limit:
            limit = self.max_limit
        return {"skip": skip, "limit": limit}


# ---------- 4. Class-based dependency: simple auth/header check ----------
class VerifyAPIKey:
    def __init__(self):
        self.valid_key = "secret123"   # in real apps, load from env/config

    def __call__(self, x_api_key: str = Header(...)):
        if x_api_key != self.valid_key:
            raise HTTPException(status_code=401, detail="Invalid API Key")
        return True


# Instantiate class-based dependencies once, reuse across routes
pagination_dep = PaginationDep(default_limit=5, max_limit=50)
verify_api_key = VerifyAPIKey()