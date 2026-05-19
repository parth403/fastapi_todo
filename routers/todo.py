from fastapi import APIRouter,Depends,status
from schema import TodoCreateUpdate,TodoResponse
from database import get_db
from models import Todo
from fastapi.exceptions import HTTPException
from sqlalchemy.orm import joinedload

router=APIRouter()

@router.post('/create-todo',response_model=TodoResponse)
def create_todo(todo:TodoCreateUpdate,db=Depends(get_db)):
    title=todo.title
    new_todo=Todo(title=title)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@router.get('/get-todo',response_model=list[TodoResponse])
def get_todo(db=Depends(get_db)):
    todos=(db.query(Todo).options(joinedload(Todo.tasks)).all())
    return todos

@router.patch('/update-todo/{todo_id}',response_model=TodoResponse)
def update_todo(todo_id:int,todo:TodoCreateUpdate,db=Depends(get_db)):
    current_todo=db.get(Todo,todo_id)
    if current_todo:
        current_todo.title=todo.title
        db.commit()
        db.refresh(current_todo)
        return current_todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Todo not found')


@router.delete('/delete-todo/{todo_id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id:int,db=Depends(get_db)):
    current_todo=db.get(Todo,todo_id)
    if current_todo:
        db.delete(current_todo)
        db.commit()
        return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Todo not found') 
