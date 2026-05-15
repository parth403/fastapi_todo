from pydantic import BaseModel,ConfigDict,Field
from datetime import datetime

class TodoCreateUpdate(BaseModel):
    title:str=Field(min_length=1,max_length=100)

class TaskResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)

    id:int
    description:str=Field(min_length=1)
    completed:bool=False
    created_at:datetime

class TodoResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:int
    title:str=Field(min_length=1,max_length=100)
    tasks:list[TaskResponse]=[]
    created_at:datetime


class TaskCreate(BaseModel):
    description:str=Field(min_length=1)

class TaskUpdate(BaseModel):
    completed:bool=False

class Formdata(BaseModel):
    username:str
    password:str
    