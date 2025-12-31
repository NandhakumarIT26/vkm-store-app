from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    phone = Column(String(15), unique=True)

    purchases = relationship("Purchase", back_populates="owner")

class Purchase(Base):
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    date = Column(Date)

    user_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="purchases")
