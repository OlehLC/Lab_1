from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
import datetime

class ExchangeRate(Base):
    __tablename__ = "exchange_rates"
    id = Column(Integer, primary_key=True, index=True)
    currency_code = Column(String(10), index=True)
    buy_rate = Column(Float)
    sell_rate = Column(Float)
    # PostgreSQL підтримує роботу з часовими поясами
    last_updated = Column(DateTime, default=datetime.datetime.utcnow)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    role = Column(String, default="user")