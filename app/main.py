from fastapi import FastAPI

app= FastAPI()

@app.get("/health_Check", tags=["Health Check"],operation_id="health_check")
def check():
    
    return {"healthy": 1, "running": "yes"}