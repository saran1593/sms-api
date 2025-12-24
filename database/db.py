from passlib.hash import argon2

db=[
    {"id": 1, "name": "Saran", "email": "saran@gmail.com", "password": argon2.hash("saran123")},
    {"id": 2, "name": "Vinu", "email": "vinu@gmail.com", "password": argon2.hash("vinu123")},
]