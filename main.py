# import dependency
from fastapi import FastAPI

# create app
app = FastAPI()

# Home Route
@app.get("/")
def home() :
    return {
        "message":"API is running"
    }

#path parameter
"""
/users/1
/users/100
with type checking
"""

## Query Parameter
"""
Extra data at the end of url_path
- key value parameters
- filtering
- searching
- sorting
/users?id=23

Default values
Multiple Qeury
"""

@app.get("/users")
def get_users(name) :
    return {
        "name" : name
    }

@app.get("/products")
def get_users(limit : int = 11) :
    return {
       "limit" : limit
    }

# Multiple parameters
@app.get("/items")
def get_items(name:str=None,price:int=0) :
    return {
        "name" : name,
        "price" : price
    }