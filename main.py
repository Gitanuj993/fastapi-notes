from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home() :
    return {
        "message" : "App is working"
    }

@app.post("/create-user")
def create_user(data:dict) :
    return {
        "message": "Request recived",
        "data" : data
    }