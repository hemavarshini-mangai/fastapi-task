#Introduction to MongoDB with FastAPI – Using Motor/PyMongo, async CRUD operations, connecting MongoDB to FastAPI.

from fastapi import FastAPI, HTTPException

from database import students_collection

from models import Student, StudentUpdate

from bson import ObjectId


app = FastAPI(
    title="FastAPI MongoDB CRUD"
)


# --------------------------------
# Convert MongoDB document
# --------------------------------

def student_response(student):

    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "age": student["age"],
        "department": student["department"],
        "email": student["email"]
    }


# --------------------------------
# HOME
# --------------------------------

@app.get("/")
async def home():

    return {
        "message": "FastAPI + MongoDB"
    }


# --------------------------------
# CREATE STUDENT
# --------------------------------

@app.post("/students")
async def create_student(student: Student):

    student_data = student.model_dump()

    result = await students_collection.insert_one(
        student_data
    )

    return {
        "message": "Student created successfully",
        "id": str(result.inserted_id)
    }


# --------------------------------
# GET ALL STUDENTS
# --------------------------------

@app.get("/students")
async def get_students():

    students = []

    cursor = students_collection.find()

    async for student in cursor:

        students.append(
            student_response(student)
        )

    return {
        "students": students
    }


# --------------------------------
# GET ONE STUDENT
# --------------------------------

@app.get("/students/{student_id}")
async def get_student(student_id: str):

    try:

        object_id = ObjectId(student_id)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    student = await students_collection.find_one(
        {
            "_id": object_id
        }
    )

    if not student:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student_response(student)


# --------------------------------
# UPDATE STUDENT
# --------------------------------

@app.put("/students/{student_id}")
async def update_student(
    student_id: str,
    student: StudentUpdate
):

    try:

        object_id = ObjectId(student_id)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    update_data = {
        key: value
        for key, value in student.model_dump().items()
        if value is not None
    }

    if not update_data:

        raise HTTPException(
            status_code=400,
            detail="No data provided for update"
        )

    result = await students_collection.update_one(
        {
            "_id": object_id
        },
        {
            "$set": update_data
        }
    )

    if result.matched_count == 0:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully"
    }


# --------------------------------
# DELETE STUDENT
# --------------------------------

@app.delete("/students/{student_id}")
async def delete_student(student_id: str):

    try:

        object_id = ObjectId(student_id)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    result = await students_collection.delete_one(
        {
            "_id": object_id
        }
    )

    if result.deleted_count == 0:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }