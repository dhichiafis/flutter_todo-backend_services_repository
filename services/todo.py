from models.model import *
from models.schemas import *
from fastapi import HTTPException,Depends
from repository.todo import *
from  sqlalchemy.orm import Session


def insert_todos(todo,user_id,db:Session):
    if len(todo.title.strip())==0:
        raise HTTPException(
            status_code=400,
            detail='todos must have title'
        )
    if len(todo.description.strip())==0:
        raise HTTPException(
            status_code=400,
            detail='todo must have a descritpion'
        )
    rep=TodoRepository(db)
    return rep.insert_todo(Todo(title=todo.title,user_id=user_id,description=todo.description))

def get_todos_service(db:Session):
    rep=TodoRepository(db)
    return rep.get_todos()

def get_todo_services(db:Session,id:int,):
    rep=TodoRepository(db)
    return rep.get_todo(id)

def get_todo_service_by_user(user_id:int,db:Session):
    rep=TodoRepository(db)
    return rep.todo_by_user_id(user_id=user_id)