from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "This is my first api with FastAPI!"}

@app.get("/name")
def read_root():
    return {"message": "Akash you will get dream job soon!"}