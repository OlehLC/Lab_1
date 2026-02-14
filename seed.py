from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    try:
        admin_user = models.User(username="oleg_admin", role="admin")
        guest_user = models.User(username="user_guest", role="user")

        db.add(admin_user)
        db.add(guest_user)

        rates = [
            models.ExchangeRate(currency_code="USD", buy_rate=41.20, sell_rate=41.85),
            models.ExchangeRate(currency_code="EUR", buy_rate=44.50, sell_rate=45.30),
            models.ExchangeRate(currency_code="USDT", buy_rate=41.45, sell_rate=41.60)
        ]

        db.add_all(rates)

        db.commit()
        print("Базу даних успішно заповнено тестовими даними!")

    except Exception as e:
        print(f"Помилка при заповненні: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()