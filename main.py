from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "My First deployed API",
            "status": "Running successfully"}

@app.get("/hello")
def hello(name: str = "Student"):
    return {"message": f"Hello, {name}!"}