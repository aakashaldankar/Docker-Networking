from fastapi import FastAPI
from pydantic import BaseModel
import logging

logging.basicConfig(level=logging.INFO)
app=FastAPI()

class Numbers(BaseModel):
    a: float
    b: float

@app.post("/add")
def add(nums: Numbers):
    logging.info(f"Received nums: a={nums.a} and b={nums.b}")
    result=nums.a+nums.b
    logging.info(f"Sending result back: {result}")
    return {"result": result}

@app.get("/health")
def health():
    return {'status': 'ok'}

