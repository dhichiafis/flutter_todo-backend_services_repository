from pydantic import BaseModel,ConfigDict
from datetime import datetime
from typing import List 



class TodoCreate(BaseModel):
    title:str
    description:str 


class TodoBase(TodoCreate):
    id:int 
    user_id:int 
    created_at:datetime
    model_config = ConfigDict(orm_mode=True)


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None

class RoleCreate(BaseModel):
    name:str 

class RoleBase(RoleCreate):
    id:int 
    model_config=ConfigDict(form_attributes=True)


class UserCreate(BaseModel):
    username:str 
    password:str 


class UserBase(BaseModel):
    id:int 
    username:str
    
    role_id:int 
    t_id:int 
    role:RoleBase
    
    model_config=ConfigDict(form_attributes=True)

class TmanagerCreate(BaseModel):
    name:str 

class TmanagerBase(TmanagerCreate):
    id:int 
    users:List[UserBase]
    model_config=ConfigDict(form_attributes=True)


class TAdmin(BaseModel):
    username:str 
    password:str 
    name:str 

class TUser(BaseModel):
    username:str 
    password:str 

class TEditore(BaseModel):
    username:str 
    password:str 