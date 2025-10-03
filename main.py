from fastapi import HTTPException
from fastapi import FastAPI , Depends
from sqlalchemy.orm import Session
from database import Base, SessionLocal, engine
from crud import UserCreate, create_user,read_user,update_user,delete_user,create_order,read_order,update_order,delete_order
from schemas import UserCreate, OrderCreate

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/user/create")
async def create_user_api(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db=db, user=user)

@app.get("/users/{user_id}")
async def read_user_api(user_id: int, db: Session = Depends(get_db)):
      db_user = read_user(db, user_id=user_id)
      if db_user is None:
          raise HTTPException(status_code=404, detail="User not found")
      return db_user  
@app.put("/user/update")
async def update_user_api(user_id: int,user: UserCreate, db: Session = Depends(get_db)):
    db_user = update_user(db, user_id=user.id,name=user.name,email=user.email) # type: ignore
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
@app.delete("/user/delete")
async def delete_user_api(user_id: int, db: Session = Depends(get_db)):
    db_user = delete_user(db, user_id) # type: ignore
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@app.post("/order/create")
async def create_order_api(order: OrderCreate, db: Session = Depends(get_db)):
    return create_order(db=db, order=order) 

@app.get("/orders/{order_id}")
async def read_order_api(order_id: int, db: Session = Depends(get_db)):     
        db_order = read_order(db, order_id=order_id)
        if db_order is None:
            raise HTTPException(status_code=404, detail="Order not found")
        return db_order
@app.put("/order/update")
async def update_order_api(order_id: int, order: OrderCreate, db: Session = Depends(get_db)):
    db_order = update_order(db, order_id=order.id,item_name=order.item_name,price=order.price) # type: ignore
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order
@app.delete("/order/delete")
async def delete_order_api(order_id: int, db: Session = Depends(get_db)):   
    db_order = delete_order(db, order_id) # type: ignore
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

