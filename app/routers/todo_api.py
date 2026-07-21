from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.database import get_db
from app.models.todo import Todo  # Ensure this points to your SQLAlchemy model
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse  # Your Pydantic schemas

router = APIRouter(prefix="/todo", tags=["todos"])


# 1. GET ALL TODOS - Must return result.scalars().all()
@router.get("/", response_model=list[TodoResponse])
async def get_todos(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Todo))
    todos = result.scalars().all()  # 👈 Extracts all records as a list
    return todos


# 2. GET TODO BY ID
@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Todo).where(Todo.id == todo_id))
    todo = result.scalar_one_or_none()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


# 3. CREATE TODO - Must call await db.commit()!
@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(todo_in: TodoCreate, db: AsyncSession = Depends(get_db)):
    new_todo = Todo(**todo_in.model_dump())
    db.add(new_todo)
    await db.commit()  # 👈 MUST commit so data is permanently saved in PostgreSQL!
    await db.refresh(new_todo)
    return new_todo


# 4. UPDATE TODO
@router.put("/update/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: int, todo_in: TodoUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Todo).where(Todo.id == todo_id))
    todo = result.scalar_one_or_none()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    for key, value in todo_in.model_dump(exclude_unset=True).items():
        setattr(todo, key, value)

    await db.commit()
    await db.refresh(todo)
    return todo


# 5. DELETE TODO
@router.delete("/delete/{todo_id}", status_code=status.HTTP_200_OK)
async def delete_todo(todo_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Todo).where(Todo.id == todo_id))
    todo = result.scalar_one_or_none()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    await db.delete(todo)
    await db.commit()
    return {"message": "Todo deleted successfully"}