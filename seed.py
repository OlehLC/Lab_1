from database import rates_collection, users_collection

def seed_data():
    # Очищення старих даних (за бажанням)
    rates_collection.delete_many({})
    users_collection.delete_many({})

    # Тестові курси валют
    rates = [
        {"currency_code": "USD", "buy_rate": 41.2, "sell_rate": 41.8},
        {"currency_code": "EUR", "buy_rate": 44.5, "sell_rate": 45.2},
        {"currency_code": "USDT", "buy_rate": 41.0, "sell_rate": 41.5}
    ]
    rates_collection.insert_many(rates)

    # Тестові користувачі
    users = [
        {"username": "admin", "role": "admin"},
        {"username": "user1", "role": "user"}
    ]
    users_collection.insert_many(users)
    print("MongoDB успішно заповнена даними!")

if __name__ == "__main__":
    seed_data()