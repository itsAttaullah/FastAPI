from sqlalchemy.orm import Session
from schemas import UserCreate, OrderCreate
from models import User,Order
from fastapi import HTTPException
def create_user(db: Session, user: UserCreate):
    db_user = User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def read_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def update_user(db: Session, user_id: int, name: str = None, email: str = None):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        if name:
            db_user.name = name
        if email:
            db_user.email = email
        db.commit()
        db.refresh(db_user)
    return db_user  
def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)                                                                                                                                                                
    db.commit()
    return db_user

def create_order(db: Session, order: OrderCreate):
    db_order = Order(item_name=order.item_name, price=order.price, user_id=order.user_id)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def read_order(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()

def update_order(db: Session, order_id: int, item_name: str = None, price: float = None):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if db_order:
        if item_name:
            db_order.item_name = item_name
        if price:
            db_order.price = price
        db.commit()
        db.refresh(db_order)
    return db_order

def delete_order(db: Session, order_id: int):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found") 
    db.delete(db_order)                                                                                                                                                                
    db.commit()
    return db_order