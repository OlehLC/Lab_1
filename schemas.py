from pydantic import BaseModel
from datetime import datetime
from typing import List

class RateBase(BaseModel):
    buy_rate: float
    sell_rate: float
    currency_id: int

class Rate(RateBase):
    id: int
    last_updated: datetime
    class Config:
        from_attributes = True

class CurrencyBase(BaseModel):
    code: str
    name: str

class Currency(CurrencyBase):
    id: int
    rates: List[Rate] = []
    class Config:
        from_attributes = True