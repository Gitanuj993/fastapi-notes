from fastapi import FastAPI
from pydantic import BaseModel

# Create Application
app = FastAPI()

# Create Storage or Database // Currently in-memory
todos = []

# Interface or Model of a ToDo
class Todo(BaseModel) :
    id : int
    name : str
    isCompleted : bool

@app.get("/")
def home() :
    return {
        "message" : "App is running"
    }

@app.post("/todo/create")
def create_todo(data:Todo) :
    # check for unique id, if not exists create a new one.
    todo_length = len(todos)
    if data.id <= 0 or data.id < todo_length -1 :
        data.id = todo_length + 1
    # put data in storage
    todos.append(data)

    # return the feedback
    return {
        "message" : "Todo Created"
    }

# Show the todos
@app.get("/todo/todos")
def get_todos() :
    print("all todo fetched")
    return {
        "todos" : todos,
        "message" : "todos fetched successfuly"

    } 

# Update the todo
@app.put("/todo/create/")
def update_todo(data:Todo) :
    todo_length = len(todos)
    if data.id <= 0 or data.id > todo_length  :
        print("No such Todo Exists")
        return {
            "message" : "Todo not found"
        }
    # update the data
    todos[data.id-1] = data
    return {
        "message" : "Todo updated",
        "data" : data
    }

# deleta a todo
@app.delete("/todo/delete/{id}")
def delete_todo(id:int) :
    todo_length = len(todos)
    if id <= 0 or id > todo_length  :
        print("todo isn't exists")
        return {
                "message" : "Todo does not exists"
            }

    print(f"deleted {todos[id-1]}")
    todos.pop(id-1)
    return {
        "message" : "todo deleted successfully"
        }
        