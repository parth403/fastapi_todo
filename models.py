from sqlalchemy import ForeignKey,DateTime,Integer,String,Boolean
from sqlalchemy.orm import Mapped,mapped_column,relationship
from database import Base
from datetime import timezone,datetime

class Todo(Base):
    __tablename__='todos'

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True,autoincrement=True)
    title:Mapped[str]=mapped_column(String,nullable=False)
    tasks:Mapped[list['Task']]=relationship('Task',back_populates='todo',lazy='joined')
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))

class Task(Base):
    __tablename__='tasks'

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True,autoincrement=True)
    description:Mapped[str]=mapped_column(String,nullable=False)
    completed:Mapped[bool]=mapped_column(Boolean,nullable=False,default=False)
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    todo_id:Mapped[int]=mapped_column(Integer,ForeignKey('todos.id'))
    todo:Mapped['Todo']=relationship('Todo',back_populates='tasks')

