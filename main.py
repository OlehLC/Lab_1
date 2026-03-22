from fastapi import FastAPI, Request, Form, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from bson import ObjectId
import database

app = FastAPI(title="NoSQL Currency System (MongoDB)")
templates = Jinja2Templates(directory="templates")

# Новий функціонал: Отримання статистики за методикою (dbStats)
def get_mongodb_stats():
    try:
        # Використання системної команди MongoDB
        stats = database.db.command("dbStats")
        count = database.rates_collection.count_documents({})
        return {
            "db_name": stats["db"],
            "collections": stats["collections"],
            "total_documents": count,
            "avg_obj_size": round(stats.get("avgObjSize", 0), 2)
        }
    except Exception as e:
        print(f"MongoDB Error: {e}")
        return {"db_name": "Error", "total_documents": 0}

def verify_admin_rights(username: str):
    user = database.users_collection.find_one({"username": username})
    if not user or user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Недостатньо прав")
    return user

@app.get("/", response_class=HTMLResponse)
async def list_exchange_rates(request: Request):
    # Отримуємо всі документи з колекцій
    rates = list(database.rates_collection.find())
    users = list(database.users_collection.find())
    stats = get_mongodb_stats()

    return templates.TemplateResponse("exchange.html", {
        "request": request,
        "rates": rates,
        "users": users,
        "stats": stats
    })

@app.post("/rates/")
async def create_rate(
        currency_code: str = Form(...),
        buy: float = Form(...),
        sell: float = Form(...),
        username: str = Form(...)
):
    verify_admin_rights(username)
    new_rate = {
        "currency_code": currency_code.upper(),
        "buy_rate": buy,
        "sell_rate": sell
    }
    database.rates_collection.insert_one(new_rate)
    return RedirectResponse(url="/", status_code=303)

@app.post("/rates/update/{rate_id}")
async def update_rate(
        rate_id: str,
        buy: float = Form(...),
        sell: float = Form(...),
        username: str = Form(...)
):
    verify_admin_rights(username)
    database.rates_collection.update_one(
        {"_id": ObjectId(rate_id)},
        {"$set": {"buy_rate": buy, "sell_rate": sell}}
    )
    return RedirectResponse(url="/", status_code=303)

@app.post("/rates/delete/{rate_id}")
async def delete_rate(rate_id: str, username: str = Form(...)):
    verify_admin_rights(username)
    database.rates_collection.delete_one({"_id": ObjectId(rate_id)})
    return RedirectResponse(url="/", status_code=303)