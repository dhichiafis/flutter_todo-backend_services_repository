from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from database import *
from models.model import *
from routes.todos import todo_router
from routes.users import users_router
from contextlib import asynccontextmanager

Base.metadata.create_all(bind=engin)

app=FastAPI()

def seed_roles(db):
    roles=['admin','user','editor']
    for role in roles:
        db_role=db.query(Role).filter(Role.name==role).first()
        if not db_role:
            role_db=Role(name=role)
            db.add(role_db)
    db.commit()

@asynccontextmanager
async def lifespan(app:FastAPI):
    db=SessionFactory()
    seed_roles(db=db)
    
    yield 
    db.close()

app=FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_methods=['*'],
    allow_credentials=True,
    allow_origins=['*'],
    allow_headers=['*']
)
app.include_router(users_router)
app.include_router(todo_router)

@app.get('/')
async def home():
    return {'message':'This is the home page'}