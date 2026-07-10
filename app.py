from fastapi import FastAPI
from src.routes.routes import router

app = FastAPI()

@app.get("/home")
async def read_root():
    return {"Hello": "World"}

app.include_router(router, prefix="/personal", tags=["Personal Info"])

