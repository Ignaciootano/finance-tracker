from fastapi import FastAPI
from database import create_db
import models

create_db()
app = FastAPI()

@app.get("/")
def home():
    return{"message": "Hello Nacho"}


