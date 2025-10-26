from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import schema, crud

router = APIRouter(prefix='/todos', tags=['todos'])

@router.get("/", response_model=list[schema.TodoOut])
def read_todos(db:Session = Depends(get_db)):
    return  crud.get_todos(db)

@router.get("/{todo_id}", response_model=schema.TodoOut)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    return crud.get_todo(db, todo_id)

@router.post("/", response_model=schema.TodoOut)
def create_new(todo:schema.TodoCreate,db:Session = Depends(get_db)):
    return crud.create_todo(db, todo)

@router.delete("/{todo_id}")
def delete(todo_id: int, db: Session = Depends(get_db)):
    if not crud.delete_todo(db, todo_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Deleted successfully"}