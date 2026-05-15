from fastapi import FastAPI
from datetime import date

app = FastAPI()

database = {
    "testperson1": {"2026-05-13" : 5},
    "testperson2": {"2026-05-13" : 1},
    "testperson3": {"2026-05-13" : 20},
}


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/users/{username}")
async def get_daily_amount_water(username: str, required_date: str = "today"):
    if username in list(database.keys()):

        if required_date == "today":
            d = str(date.today())
        else:
            d = required_date

        if d in list(database[username].keys()):
            return {
                "amount_water": database[username][d], 
                "unit": "liter"
            }
        else:
            return {"message": "Error: no entry at that date."}
    else:
        return {"message": "Error: user doesn't exist."}
    

@app.post("/users/{username}")
async def add_amount_water(username):
    pass