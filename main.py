from fastapi import FastAPI
from database import Base,engine
from routers.todo import router as todo_router
from routers.tasks import router as task_router

Base.metadata.create_all(bind=engine)
app=FastAPI()

@app.get('/')
def home():
    return {'msg':'Hello'}

app.include_router(todo_router,tags=['todos'])
app.include_router(task_router,tags=['tasks'])



# @app.post('/login')
# def login(data:Annotated[Formdata,Form()]):
#     return data

# @app.post('/upload')
# def upload_files(file:Annotated[list[bytes],File()]):
#     return {'file_length':len(file)}