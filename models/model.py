from database import Base

from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship


class Tmanager(Base):
    __tablename__='tmanagers'
    id=Column('id',Integer,primary_key=True)
    name=Column('name',String,unique=True)

    users=relationship('User',back_populates='tmanager')

class Role(Base):
    __tablename__='roles'
    id=Column('id',Integer,primary_key=True)
    name=Column('name',String,unique=True)
    users=relationship('User',back_populates='role')

class User(Base):
    __tablename__='users'
    id=Column('id',Integer,primary_key=True)
    role_id=Column('role_id',Integer,ForeignKey('roles.id'))
    t_id=Column('t_id',Integer,ForeignKey('tmanagers.id'))
    username=Column('username',String,unique=True)
    password=Column('password',String)
    created_at=Column('created_at',DateTime,default=datetime.now)

    tmanager=relationship('Tmanager',back_populates='users')
    role=relationship('Role',back_populates='users')
    todos=relationship('Todo',back_populates='user')

class Todo(Base):
    __tablename__='todos'
    id=Column('id',Integer,primary_key=True)
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    title=Column('title',String)
    description=Column('description',String)
    created_at=Column('created_at',DateTime,default=datetime.now)

    user=relationship('User',back_populates='todos')