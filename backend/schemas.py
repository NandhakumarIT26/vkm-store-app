from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    name: str
    phone: str

class PurchaseCreate(BaseModel):
    amount: float
    date: date
    user_id: int
