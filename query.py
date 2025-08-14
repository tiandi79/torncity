import uvicorn
from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
import heart_beat
import os

os.system("echo off | clip")

@asynccontextmanager
async def lifespan(app: FastAPI):
    heart_beat.starttask()
    yield
    heart_beat.closetask()

app = FastAPI(lifespan=lifespan)

@app.post("/")
async def root(request: Request):
    data = await request.json() 
    await heart_beat.process(data)

if __name__ == "__main__":
    uvicorn.run(app, port=3333, log_level="error")
