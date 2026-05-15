from fastapi import FastAPI,HTTPException,Depends,status,Form,File,UploadFile
from schema import TodoCreateUpdate,TodoResponse,Formdata
from database import get_db
from models import Todo
from database import Base,engine
from sqlalchemy.orm import selectinload,joinedload,session
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated

Base.metadata.create_all(bind=engine)
app=FastAPI()

@app.get('/')
def home():
    return {'msg':'Hello'}

@app.post('/create-todo',response_model=TodoResponse)
def create_todo(todo:TodoCreateUpdate,db=Depends(get_db)):
    title=todo.title
    new_todo=Todo(title=title)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@app.get('/get-todo',response_model=list[TodoResponse])
def get_todo(db=Depends(get_db)):
    todos=(db.query(Todo).options(joinedload(Todo.tasks)).all())
    return todos

@app.patch('/update-todo/{todo_id}',response_model=TodoResponse)
def update_todo(todo_id:int,todo:TodoCreateUpdate,db=Depends(get_db)):
    current_todo=db.get(Todo,todo_id)
    if current_todo:
        current_todo.title=todo.title
        db.commit()
        db.refresh(current_todo)
        return current_todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Todo not found')


@app.delete('/delete-todo/{todo_id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id:int,db=Depends(get_db)):
    current_todo=db.get(Todo,todo_id)
    if current_todo:
        db.delete(current_todo)
        db.commit()
        return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Todo not found') 



# @app.post('/login')
# def login(data:Annotated[Formdata,Form()]):
#     return data

# @app.post('/upload')
# def upload_files(file:Annotated[list[bytes],File()]):
#     return {'file_length':len(file)}