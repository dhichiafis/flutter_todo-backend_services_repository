from database import Base

from sqlalchemy import Column,Integer,String,DateTime
from datetime import datetime



class Todo(Base):
    __tablename__='todos'
    id=Column('id',Integer,primary_key=True)
    title=Column('title',String)
    description=Column('description',String)
    created_at=Column('created_at',DateTime,default=datetime.now)