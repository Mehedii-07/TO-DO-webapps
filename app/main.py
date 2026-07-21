from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import engine, text
from app.db.database import engine
from app.routers import todo_api







@asynccontextmanager
async def lifespan(app: FastAPI):
    
    # --- STARTUP ---
    print("Attempting to connect to DB...")
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        print("✅Successfully connected to DB!")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")

    yield

    # --- SHUTDOWN ---
    await engine.dispose()
    print("Shutting down application...")
    print("Closing all database connections in the pool...")
    await engine.dispose()
    print("Database connection pool safely cleared.")


app=FastAPI(
    title="Todo App",
    description="this is my fastapi project",
    version="0.1.0",
    lifespan=lifespan

)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "https://todoapp.vercel.app",  # 👈 Add your live Vercel URL here
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(todo_api.router)
@app.get("/",tags=["root"])
async def root():
    return {"message":"welcome to the todo aPI", "version":"0.1.0"}
