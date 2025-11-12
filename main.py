from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import json


def load_data() -> json:
    with open ("data.json") as f:
        return json.load(f)
    
def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)


app = FastAPI()

@app.get("/")
async def read_maim_tab():
    return {"massage": "Hellow from FastApi"}
    

@app.get("/items")
async def read_items():
    return (load_data())
    

@app.put("/items/{item_id}")
async def update_price(item_id : int , price):
    a = load_data()
    for item in a:
        if item["id"] == item_id:
            item["price"] = float(price)
            save_data(a)
            return {"item update": item}
    raise HTTPException(status_code=404, detail="Item not added")
