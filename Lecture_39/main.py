from fastapi import FastAPI

from schema import Priority, TaskCreateRequest, TaskStatus


app = FastAPI(
    title="Tasks API",
    version="1.0.0"
)


@app.get("/tasks/options")
async def get_task_options():
    return {
        "TaskStatus": TaskStatus.__members__,
        "Priority": Priority.__members__
    }


@app.post("/tasks")
async def create_task(data: TaskCreateRequest):
    return data