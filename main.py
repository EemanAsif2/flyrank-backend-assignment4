from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Field, Session, create_engine, select
from typing import Optional

app = FastAPI(
    title="FlyRank Task API",
    description="A simple Task Management REST API built with FastAPI.",
    version="2.0.0",
)

DATABASE_URL = "sqlite:///tasks.db"


engine = create_engine(DATABASE_URL, echo=False)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        existing_tasks = session.exec(select(Task)).all()

        if not existing_tasks:
            sample_tasks = [
                Task(title="Learn FastAPI", done=False),
                Task(title="Build CRUD API", done=False),
                Task(title="Submit FlyRank assignment", done=True),
            ]

            session.add_all(sample_tasks)
            session.commit()


class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    done: bool = False


class TaskCreate(SQLModel):
    title: str


class TaskUpdate(SQLModel):
    title: str
    done: bool


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get(
    "/",
    summary="API Information",
    description="Returns basic information about the API.",
)
def root():
    return {
        "name": "Task API",
        "version": "2.0.0",
        "endpoints": [
            "/health",
            "/tasks",
        ],
    }


@app.get(
    "/health",
    summary="Health Check",
    description="Checks whether the API is running.",
)
def health():
    return {"status": "ok"}


@app.get(
    "/tasks",
    response_model=list[Task],
    summary="Get All Tasks",
    description="Returns all tasks stored in the SQLite database.",
)
def get_tasks():
    with Session(engine) as session:
        tasks = session.exec(select(Task)).all()
        return tasks


@app.get(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Get Task by ID",
    description="Returns a single task using its ID.",
)
def get_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)

        if task:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found",
    )


@app.post(
    "/tasks",
    response_model=Task,
    status_code=201,
    summary="Create Task",
    description="Creates a new task.",
)


def create_task(task: TaskCreate):
    with Session(engine) as session:
        new_task = Task(
            title=task.title,
            done=False
        )

        session.add(new_task)
        session.commit()
        session.refresh(new_task)

        return new_task


@app.put(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Update Task",
    description="Updates an existing task.",
)


def update_task(task_id: int, updated_task: TaskUpdate):
    with Session(engine) as session:
        task = session.get(Task, task_id)

        if not task:
            raise HTTPException(
                status_code=404,
                detail=f"Task {task_id} not found",
            )

        task.title = updated_task.title
        task.done = updated_task.done

        session.add(task)
        session.commit()
        session.refresh(task)

        return task


@app.delete(
    "/tasks/{task_id}",
    status_code=204,
    summary="Delete Task",
    description="Deletes a task using its ID.",
)


def delete_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)

        if not task:
            raise HTTPException(
                status_code=404,
                detail=f"Task {task_id} not found",
            )

        session.delete(task)
        session.commit()

        return