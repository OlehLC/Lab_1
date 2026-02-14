from fastapi import FastAPI, Depends, Request, Form, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import models, database

# Створення таблиць при запуску
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Currency Exchange System API",
    description="Система обміну валют з перевіркою ролей через БД",
    version="2.2.0"
)

templates = Jinja2Templates(directory="templates")

# Функція перевірки ролі користувача в базі даних
def verify_admin_rights(username: str, db: Session):
    user = db.query(models.User).filter(models.User.username == username).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Користувача не знайдено в системі"
        )

    if user.role != "admin":
        print(f"--- ВІДМОВА: Користувач '{username}' має роль '{user.role}' і не є адміном ---")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Доступ заборонено: роль '{user.role}' не має прав на цю операцію"
        )

    print(f"--- УСПІХ: Адміністратор '{username}' авторизований ---")
    return user

@app.get("/", response_class=HTMLResponse, tags=["Клієнтська частина"])
def list_exchange_rates(request: Request, db: Session = Depends(database.get_db)):
    rates = db.query(models.ExchangeRate).all()
    # Отримуємо список юзерів, щоб викладач бачив їх на сторінці
    users = db.query(models.User).all()
    return templates.TemplateResponse("exchange.html", {
        "request": request,
        "rates": rates,
        "users": users
    })

@app.post("/rates/", tags=["Адміністрування"])
def create_rate(
        currency_code: str = Form(...),
        buy: float = Form(...),
        sell: float = Form(...),
        username: str = Form(...), # Тепер вводимо ім'я користувача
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

@app.post("/rates/update/{rate_id}", tags=["Адміністрування"])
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

@app.post("/rates/delete/{rate_id}", tags=["Адміністрування"])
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