from fastapi import FastAPI
app = FastAPI()

d = {1: {"name": "Python"}}

@app.post("/insert datas")
def update(id:int,name:str):
    d[id]={"name":name}
    return d[id]

@app.get("/")
def get_details():
    return d


@app.put("/update or edit the data")
def update(id:int,name:str):
    if id in d:
        d[id]=name
        return {"data update successfully"}
    return {"not found"}
