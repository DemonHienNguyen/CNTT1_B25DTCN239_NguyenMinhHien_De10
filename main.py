from fastapi import FastAPI
from database import create_all
from Models import *
from Exceptions import http_except
from Routers import TickRouter, MoRouter
app = FastAPI(
    version="3.6.7"
)

http_except(app)
create_all()

app.include_router(TickRouter)
app.include_router(MoRouter)

@app.get("/")
def home():
    return {
        "message": "API đang chạy !"
    }