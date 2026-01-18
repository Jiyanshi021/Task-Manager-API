from fastapi import FastAPI
from app.core.config import settings 
from app.database.session import engine 
from app.database.base import Base
from app.routers import auth 

app = FastAPI(title=settings.PROJECT_NAME)

#Create tables (only for dev)
Base.metadata.create_all(bind = engine)

app.include_router(auth.router)

@app.get("/")
async def health_check():
    return {"status":"ok"}