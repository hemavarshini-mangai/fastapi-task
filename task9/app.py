#population finder with json
import os
import json
import uvicorn
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Load population.json relative to this script's location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "population.json"), "r", encoding="utf-8") as file:
    population = json.load(file)


@app.get("/population/{country}")
def get_population(country: str):
    # Case-insensitive lookup
    match = next((k for k in population if k.lower() == country.lower()), None)

    if match:
        return {
            "country": match,
            "population": population[match]
        }

    raise HTTPException(status_code=404, detail="Country not found")


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)