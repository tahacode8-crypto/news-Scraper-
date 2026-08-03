from fastapi import FastAPI
from main import main

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "News Aggregator API is running"
    }


@app.post("/run")
def run_news():
    result = main()

    return {
        "status": "success",
        "result": result
    }