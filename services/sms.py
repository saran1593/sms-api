from database.db import db
from passlib.hash import argon2

def login(email: str, password: str):
    for user in db:
        if user["email"] == email and argon2.verify(password, user["password"]):
            return {"message": f"{user['name']} logged in successfully"}
    return {"message": "invalid credentials"}

def create_student(name: str, email: str, password: str):
    student_id = len(db)+ 1
    hashed_password= argon2.hash(password)
    
    db.append({"id": student_id, "name": name, "email": email, "password":hashed_password})
    
    return {" message":" Data inserted successfully"}

def get_students():
    return db

def get_student_by_id(student_id: int):
    for user in db:
         if user["id"] == student_id:
             return user
    return {"message": "Student not found"}