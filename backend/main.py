from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas
from fastapi.middleware.cors import CORSMiddleware


models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- CREATE USER ----------
@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(name=user.name, phone=user.phone)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created", "user_id": new_user.id}

# ---------- LOG PURCHASE ----------
@app.post("/purchase")
def log_purchase(purchase: schemas.PurchaseCreate, db: Session = Depends(get_db)):
    new_purchase = models.Purchase(
        amount=purchase.amount,
        date=purchase.date,
        user_id=purchase.user_id
    )
    db.add(new_purchase)
    db.commit()
    return {"message": "Purchase logged"}

# ---------- GET PURCHASES BY USER ----------
@app.get("/purchases/{user_id}")
def get_user_purchases(user_id: int, db: Session = Depends(get_db)):
    purchases = db.query(models.Purchase).filter(models.Purchase.user_id == user_id).all()

    return [{
        "id": p.id,
        "amount": p.amount,
        "date": p.date
    } for p in purchases]


@app.get("/get-users")
def get_all_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return [{
        "id": u.id,
        "name": u.name,
        "phone": u.phone
    } for u in users]