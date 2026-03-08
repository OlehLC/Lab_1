from fastapi import FastAPI, Depends, Request, Form, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import models, database
import psycopg2

# Створення таблиць при запуску через SQLAlchemy
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="PostgreSQL Currency System",
    description="ЛР №2: Міграція на PostgreSQL та використання Psycopg2",
    version="3.0.0"
)

templates = Jinja2Templates(directory="templates")

def get_db_stats_raw():
    try:
        # Пряме підключення через psycopg2 за методикою
        conn = psycopg2.connect(
            dbname="finance_exchange",
            user="postgres",
            password="masterkey",
            host="127.0.0.1",
            port="5432"
        )
        cursor = conn.cursor()

        # Виконання SQL запитів через курсор
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]

        cursor.execute("SELECT count(*) FROM exchange_rates;")
        count = cursor.fetchone()[0]

        cursor.close()
        conn.close()
        return {"version": version, "count": count}
    except Exception as e:
        print(f"DATABASE ERROR: {e}")
        return {"version": "Error connect to PG", "count": 0}

def verify_admin_rights(username: str, db: Session):
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user or user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Недостатньо прав або користувача не знайдено"
        )
    return user

@app.get("/", response_class=HTMLResponse)
def list_exchange_rates(request: Request, db: Session = Depends(database.get_db)):
    rates = db.query(models.ExchangeRate).all()
    users = db.query(models.User).all()
    stats = get_db_stats_raw()
    return templates.TemplateResponse("exchange.html", {
        "request": request,
        "rates": rates,
        "users": users,
        "stats": stats
    })

@app.get("/db-info", tags=["Новий функціонал (Psycopg2)"])
def get_postgresql_info(username: str, db: Session = Depends(database.get_db)):
    verify_admin_rights(username, db)
    try:
        conn = psycopg2.connect(
            dbname="finance_exchange",
            user="postgres",
            password="masterkey",
            host="127.0.0.1",
            port="5432"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        cursor.execute("SELECT count(*) FROM exchange_rates;")
        rates_count = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return {
            "database": "PostgreSQL",
            "server_version": version,
            "total_exchange_rates": rates_count
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/rates/")
def create_rate(
        currency_code: str = Form(...),
        buy: float = Form(...),
        sell: float = Form(...),
        username: str = Form(...),
        db: Session = Depends(database.get_db)
):
    verify_admin_rights(username, db)
    new_rate = models.ExchangeRate(
        currency_code=currency_code.upper(),
        buy_rate=buy,
        sell_rate=sell
    )
    db.add(new_rate)
    db.commit()
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)

@app.post("/rates/update/{rate_id}")
def update_rate(
        rate_id: int,
        buy: float = Form(...),
        sell: float = Form(...),
        username: str = Form(...),
        db: Session = Depends(database.get_db)
):
    verify_admin_rights(username, db)
    rate = db.query(models.ExchangeRate).filter(models.ExchangeRate.id == rate_id).first()
    if rate:
        rate.buy_rate = buy
        rate.sell_rate = sell
        db.commit()
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)

@app.post("/rates/delete/{rate_id}")
def delete_rate(
        rate_id: int,
        username: str = Form(...),
        db: Session = Depends(database.get_db)
):
    verify_admin_rights(username, db)
    rate = db.query(models.ExchangeRate).filter(models.ExchangeRate.id == rate_id).first()
    if rate:
        db.delete(rate)
        db.commit()
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)