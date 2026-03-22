from pymongo import MongoClient

# Параметри підключення до MongoDB
MONGO_DETAILS = "mongodb://localhost:27017/"
client = MongoClient(MONGO_DETAILS)

# Назва бази даних
db = client["finance_exchange_db"]

# Колекції (аналоги таблиць)
rates_collection = db["exchange_rates"]
users_collection = db["users"]

def get_nosql_db():
    return db