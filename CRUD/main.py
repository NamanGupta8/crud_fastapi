from fastapi import FastAPI
from src.index import router as index_router
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Server Works"}

app.include_router(index_router)