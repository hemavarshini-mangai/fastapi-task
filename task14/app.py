#Middleware in FastAPI – Custom middleware, CORS, request/response logging, timing middleware.
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middleware import logging_middleware, timing_middleware


app = FastAPI(title="FastAPI Middleware Demo")


# -----------------------------
# CORS Middleware
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # In production, specify allowed domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Custom Logging Middleware
# -----------------------------
app.middleware("http")(logging_middleware)


# -----------------------------
# Timing Middleware
# -----------------------------
app.middleware("http")(timing_middleware)


# -----------------------------
# Routes
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI Middleware Demo"
    }


@app.get("/employee/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id,
        "name": "Hema",
        "department": "IT"
    }


@app.get("/department")
def get_department(department: str = "IT"):
    return {
        "department": department
    }