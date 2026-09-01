from pymongo import AsyncMongoClient


# --------------------------------
# MongoDB Connection
# --------------------------------

MONGO_URL = "mongodb://localhost:27017"

client = AsyncMongoClient(MONGO_URL)


# --------------------------------
# Database
# --------------------------------

database = client["college_db"]


# --------------------------------
# Collection
# --------------------------------

students_collection = database["students"]