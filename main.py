from fastapi import FastAPI
from routes.sms import api


app = FastAPI(title="Student Management API")

app.include_router(api)

