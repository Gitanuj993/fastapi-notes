from fastapi import FastAPI
from pydantic import BaseModel

from pydantic import RootModel

app = FastAPI()

@app.get("/")
def home() :
    return {
        "message" : "App is working"
    }

class User(BaseModel) :
    name : str
    age : int
    address :Address

class Address(BaseModel):
    city : str
    pincode : int

users = []
@app.post("/create-user")
def create_user(data:User) :
    users.append(data)
    print("user created")
    return {
        "message": "Request recived",
        "data" : data
    }


@app.get("/users")
def show_users():
    return {
        "data" : users
    }