from passlib.hash import argon2
from models.student import Student

def create_student(db,name: str, email: str, password: str, age:int):
    hashPassword = argon2.hash(password)
    new_student = Student(name=name, email=email, password=hashPassword, age=age)
    db.add(new_student)
    # db.add_all([student1, student2])
    db.commit()
    
    db.refresh(new_student)
    return {"message": "Student created successfully"}

def get_students(db, id: int ):
    students = db.query(Student).filter(id= Student.id).first()
    return students 