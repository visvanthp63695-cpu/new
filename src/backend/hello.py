
from fastapi import FastAPI

app = FastAPI()

d = {1: {"name": "Python"}}


# POST - Insert data
@app.post("/insert")
def insert(id: int, name: str):
    d[id] = {"name": name}
    return d[id]


# GET - Get all data
@app.get("/")
def get_details():
    return d


# PUT - Update data
@app.put("/update")
def update(id: int, name: str):
    if id in d:
        d[id] = {"name": name}
        return {"message": "Data updated successfully"}

    return {"message": "Not found"}


# DELETE - Delete data
@app.delete("/delete")
def delete(id: int):
    if id in d:
        del d[id]
        return {"message": "Data deleted successfully"}

    return {"message": "ID not found"}
