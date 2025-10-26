from pydantic import BaseModel


class TodoBase(BaseModel):
    title: str
    description: str | None = None

class TodoCreate(BaseModel):
    title: str
    description: str | None = None

class TodoOut(TodoBase):
    id: int
    completed: bool

    class Config:
        orm_mode = True