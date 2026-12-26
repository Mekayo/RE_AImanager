from fastapi import FastAPI
from app.routers import auth_route

app = FastAPI()

app.include_router(auth_route.router)


@app.get("/health_Check", tags=["Health Check"], operation_id="health_check")
def check():
    return {"healthy": 1, "running": "yes"}