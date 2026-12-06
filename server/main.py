from database import engine
from fastapi import FastAPI
from models.base import Base
from routes.auth import router

app = FastAPI()


app.include_router(router,prefix = '/auth')


Base.metadata.create_all(engine)