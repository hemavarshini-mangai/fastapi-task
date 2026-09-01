#Dependency Injection – Depends(), shared logic (DB sessions, pagination params), class-based dependencies.
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import uvicorn

from database import engine, Base
import models
import schemas
from dependencies import get_db, pagination_params, pagination_dep, verify_api_key

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Items API. Visit /docs to explore."}


# ---------- Using function-based pagination dependency ----------
@app.get("/items/", response_model=List[schemas.ItemResponse])
def get_items(
    pagination: dict = Depends(pagination_params),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.Item)
        .offset(pagination["skip"])
        .limit(pagination["limit"])
        .all()
    )


# ---------- Using class-based pagination dependency ----------
@app.get("/items/class-pagination/", response_model=List[schemas.ItemResponse])
def get_items_class_pagination(
    pagination: dict = Depends(pagination_dep),
    db: Session = Depends(get_db),
):
    return (
        db.query(models.Item)
        .offset(pagination["skip"])
        .limit(pagination["limit"])
        .all()
    )


# ---------- Create item (just uses get_db) ----------
@app.post("/items/", response_model=schemas.ItemResponse)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = models.Item(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


# ---------- Protected route: requires API key via class-based dependency ----------
@app.delete("/items/{item_id}")
def delete_item(
    item_id: int,
    db: Session = Depends(get_db),
    authorized: bool = Depends(verify_api_key),
):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"message": "Item deleted successfully"}


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)