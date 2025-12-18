from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from database import *
from routes.todos import todo_router
Base.metadata.create_all(bind=engin)

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_methods=['*'],
    allow_credentials=True,
    allow_origins=['*'],
    allow_headers=['*']
)
app.include_router(todo_router)

@app.get('/')
async def home():
    return {'message':'This is the home page'}