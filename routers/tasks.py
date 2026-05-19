from fastapi import APIRouter,Depends,HTTPException,status
from database import get_db
from schema import TaskResponse,TaskCreate,TaskUpdate,TodoResponse
from models import Task,Todo
from sqlalchemy import select

router=APIRouter()


@router.post('/create_task',response_model=TaskResponse)
def create_task(todo_id:int,task:TaskCreate,db=Depends(get_db)):
    current_todo=db.get(Todo,todo_id)
    if current_todo:
        description=task.description
        new_task=Task(description=description,todo_id=current_todo.id)
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        return new_task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Todo not found')

@router.put('/update_task/{task_id}',response_model=TodoResponse)
def update_task(todo_id:int,task_id:int,task:TaskUpdate,db=Depends(get_db)):
        q=select(Task).where(Task.id==task_id,Task.todo_id==todo_id)
        current_task=db.scalar(q)
        if current_task is None:
             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Task not found')
        update_data=task.model_dump(exclude_unset=True)

        for key,value in update_data.items():
             setattr(current_task,key,value)
        db.commit()
        db.refresh(current_task)
        return current_task.todo    

@router.delete('/delete_task/{task_id}')
def delete_task(task_id:int,todo_id:int,db=Depends(get_db)):
    q=select(Task).where(Task.id==task_id,Task.todo_id==todo_id)
    current_task=db.scalar(q)
    db.delete(current_task)
    db.commit()
    return