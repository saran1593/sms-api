from fastapi import FastAPI
from routes.sms import api
from database.db import engine, Base

app = FastAPI(title="Student Management API")

app.include_router(api)

Base.metadata.create_all(bind=engine)

