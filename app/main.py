from fastapi import FastAPI

from app.routers import task

app = FastAPI(title="Tasks Server", version="1.0")

app.include_router(router=task.router, prefix="/task", tags=["Tasks"])
