from fastapi import FastAPI
from routes.user_routes import router as user_router
from database.database import engine
from database import models
from database.database import SessionLocal
from fastapi import Depends

app = FastAPI()
app.include_router(user_router)

models.Base.metadata.create_all(bind=engine) #Isso cria a tabela quando o servidor sobe.
