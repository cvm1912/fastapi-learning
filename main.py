from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}


@app.get("/contact")
def contact():
    return {
    "name": "Shivam",
    "email": "shivam@example.com",
    "technology": "FastAPI"
}

@app.get("/student/{student_id}")
def get_student(student_id):
    return {"student_id":student_id}

# Query parameters and Optional Query Parameters

@app.get("/course")
def get_students(coruse:str | None = None):
    return {"course": coruse}

# Default value for query parameters
@app.get("/courses")
def get_courses(course:str = "Python"):
    return {"course": course}

# Example of query parameters with multiple values
@app.get("/products")
def get_products(
    name: str | None = None,
    price: float | None = None,
    in_stock: bool | None = None
):
    return {
    "name": name,
    "price": price,
    "in_stock": in_stock
}

# Define Student Model

class Student(BaseModel):
    name:str = Field(min_length=2, max_length=50)
    age:int = Field(gt=3, lt=20)
    email:str = Field(pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    course: str | None = None
    isActive:bool = Field(default=False)

@app.post("/student")
def create_student(student: Student):
    return {"message": "Student created successfully", "student": student}





