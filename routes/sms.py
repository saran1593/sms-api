from fastapi import APIRouter
from services.sms import get_students, login, create_student, get_student_by_id
from models.schema import Login, CreateStudent, Student

api = APIRouter()

@api.get("/get-students")
def get_student():
    return get_students()

@api.post("/login")
def login_user(user: Login):
    return login(user.email, user.password)

@api.post("/create-student")
def create_students(student: CreateStudent):
    return create_student(student.name, student.email, student.password)

@api.post("/get-student-by-id")
def get_studentbyid(student_id: Student):
    return get_student_by_id(student_id.id)