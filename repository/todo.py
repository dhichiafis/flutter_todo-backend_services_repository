from sqlalchemy.orm import Session 

from models.model import *

class TodoRepository:

    def __init__(self,sess:Session):
        self.sess:Session=sess

    def insert_todo(self,todo):
        self.sess.add(todo)
        self.sess.commit()
        self.sess.refresh(todo)
        return todo 
    
    def get_todo(self,id:int):
        todo=self.sess.query(Todo).filter(Todo.id==id).first()
        return todo 
    
    def get_todos(self):
        todos=self.sess.query(Todo).all()
        return todos 
    

    def delete_todo(self,id:int):
        todo=self.sess.query(Todo).filter(Todo.id==id).delete()
        self.sess.commit()

        return todo
    
    def todo_by_user_id(self,user_id:int):
        todos=self.sess.query(Todo).filter(Todo.user_id==user_id).all()

        return todos 