from fastapi import APIRouter, Depends
from services.sms import  create_student, get_students
from models.schema import  CreateStudent
from database.deps import get_db
from sqlalchemy.orm import Session
api = APIRouter()


@api.post("/create-student")
def create_students(student: CreateStudent,db:Session=Depends(get_db)):
    return create_student(db,student.name, student.email, student.password, student.age)

@api.get("/get-students")
def get_student(db:Session=Depends(get_db)):
    return get_students(db)