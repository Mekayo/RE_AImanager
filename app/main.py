from fastapi import FastAPI
from app.routers import auth_route

app = FastAPI()

app.include_router(auth_route.router)  