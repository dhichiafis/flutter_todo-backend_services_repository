from fastapi import APIRouter,Depends,status
from database import *
from sqlalchemy.orm import Session 
from models.schemas import TodoCreate
from services.todo import *
from typing import List 


todo_router=APIRouter(
    tags=['todos'],prefix='/todos'
)

@todo_router.post('/new',response_model=TodoBase)
async def create_todo(todo:TodoCreate,db:Session=Depends(connect)):
    return insert_todos(todo=todo,db=db)


@todo_router.get('/all',response_model=List[TodoBase])
async def get_todos(db:Session=Depends(connect)):

    return get_todos_service(db=db)


@todo_router.get('/{id}',response_model=TodoBase)
async def get_todo(id:int,db:Session=Depends(connect)):
    return get_todo_services(id=id,db=db)