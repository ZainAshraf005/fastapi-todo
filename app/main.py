from fastapi import FastAPI

from app.database import Base, engine
from app.router import todo

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(todo.router)


@app.get("/")
def read_root():
    return "api is running"