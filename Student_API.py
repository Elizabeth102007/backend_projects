from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel, Field

class Student(BaseModel):
    id: int
    name: str = Field(min_length=2, max_length= 100)
    email: str
    grade: float = Field(ge=0, le=100)

class StudentCreate(BaseModel):
      name: str = Field(min_length=2, max_length= 100)
      email: str
      grade: float = Field(ge=0, le=100)
students = []
app = FastAPI()

@app.post("/students")
async def create_student(student_data: StudentCreate):
     new_id = len(students) + 1
     new_student = Student(
          id = new_id,
          name = student_data.name,
          email= student_data.email,
          grade = student_data.grade
     )
     students.append(new_student)
     return new_student

@app.get("/students")
async def get_all_students():
          return students


@app.get("/students/{student_id}")
async def get_a_student(student_id: int):
     for student in students:
          if student.id == student_id:
             return student
     raise HTTPException(status_code=404, detail= "Student not found")
    
     

                     