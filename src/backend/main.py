from fastapi import FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

app = FastAPI()

# Database connection
database_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Latha@14",
    host="localhost",
    port=3306,
    database="college"
)

engine = create_engine(database_url)


# Student model
class Student(BaseModel):
    name: str
    age: int = Field(gt=0)
    dep: str = Field(min_length=2)


# GET - Display all students
@app.get("/students")
def get_students():
    with engine.connect() as con:
        result = con.execute(
            text("SELECT * FROM student")
        )

        return [dict(row._mapping) for row in result]


# POST - Insert student
@app.post("/students")
def create_student(student: Student):
    with engine.begin() as con:
        con.execute(
            text("""
                INSERT INTO student (name, age, dep)
                VALUES (:name, :age, :dep)
            """),
            student.model_dump()
        )

    return {"message": "Student inserted successfully"}


# PUT - Update student details
@app.put("/students/{id}")
def update_student(name: str, student: Student):

    with engine.begin() as con:

        result = con.execute(
            text("""
                UPDATE student
                SET name = :name,
                    age = :age,
                    dep = :dep
                WHERE name = :name
            """),
            {
                "name": name,
                **student.model_dump()
            }
        )

        if result.rowcount == 0:
            return {"message": "Student not found"}

    return {"message": "Student updated successfully"}

# PATCH - Update particular details
@app.patch("/students/{id}")
def patch_student(name: str, student: dict):

    with engine.begin() as con:

        result = con.execute(
            text("""
                SELECT * FROM student WHERE name = :name
            """),
            {"name": name}
        )

        existing = result.fetchone()

        if existing is None:
            return {"message": "Student not found"}

        allowed_fields = ["name", "age", "dep"]

        for key in student:
            if key not in allowed_fields:
                return {"message": f"Invalid field: {key}"}

        if not student:
            return {"message": "No data provided"}

        for key, value in student.items():
            if key == "name" and (not isinstance(value, str) or not value.strip()):
                return {"message": "Invalid name"}
            if key == "age" and (not isinstance(value, int) or isinstance(value, bool) or value <= 0):
                return {"message": "Age must be greater than 0"}
            if key == "dep" and (not isinstance(value, str) or len(value.strip()) < 2):
                return {"message": "Department must have at least 2 characters"}

        fields = ", ".join(
            f"{key} = :{key}" for key in student
        )

        query = text(
            f"UPDATE student SET {fields} WHERE id = :id"
        )

        con.execute(query, {**student, "id": id})

    return {"message": "Student details partially updated"}

# DELETE - Delete student
@app.delete("/students/{id}")
def delete_student(name: str):

    with engine.begin() as con:

        result = con.execute(
            text("""
                DELETE FROM student
                WHERE name = :name
            """),
            {"name": name}
        )

        if result.rowcount == 0:
            return {"message": "Student not found"}

    return {"message": "Student deleted successfully"}