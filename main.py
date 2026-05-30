from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, engine, Base
import models
import schemas
import razorpay
import os
from dotenv import load_dotenv

load_dotenv()   


RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
RAZORPAY_SECRET = os.getenv("RAZORPAY_SECRET")

client = razorpay.Client(
    auth=(RAZORPAY_KEY_ID, RAZORPAY_SECRET)
)


Base.metadata.create_all(bind=engine)
app = FastAPI(title="E-commerce")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- DB DEPENDENCY ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Welcome to SOULUXE.in"}

# ---------------- USER ----------------
@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    return {"message": "User created"}

@app.post("/login")
def login(user:schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user or db_user.password != user.password:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    return {
        "name": db_user.name,
        "email": db_user.email
    }
    

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()

@app.post("/category")
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    new_category = models.Category(**category.dict())
    db.add(new_category)
    db.commit()
    return {"message": "Category added"}

@app.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    return db.query(models.Category).all()

# ---------------- PRODUCT ----------------
@app.post("/product")
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):

    # Check if category exists
    category = db.query(models.Category).filter(models.Category.id == product.category_id).first()

    if not category:
        raise HTTPException(status_code=400, detail="Category not found")

    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()

    return {"message": "Product added"}

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

# ---------------- CART ----------------
@app.post("/cart/add")
def add_to_cart(cart: schemas.CartCreate, db: Session = Depends(get_db)):
    item = models.Cart(**cart.dict())
    db.add(item)
    db.commit()
    return {"message": "Added to cart"}

# ---------------- ORDER ----------------
@app.post("/order")
def place_order(user_id: int, db: Session = Depends(get_db)):

    cart_items = db.query(models.Cart).filter(
        models.Cart.user_id == user_id
    ).all()

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="Cart empty"
        )

    total = 0

    for item in cart_items:
        product = db.query(models.Product).filter(
            models.Product.id == item.product_id
        ).first()

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        if item.quantity > product.stock:
            raise HTTPException(
                status_code=400,
                detail="Insufficient stock"
            )

        total += product.price * item.quantity


    order = models.Order(
        user_id=user_id,
        total_amount=total,
        status="pending"
    )

    db.add(order)
    db.commit()
    db.refresh(order)


    # Create Razorpay order ONCE
    payment_order = client.order.create({
        "amount": int(total * 100),
        "currency": "INR",
        "payment_capture": 1
    })

    order.razorpay_order_id = payment_order["id"]
    db.commit()


    return {
        "order_id": order.id,
        "razorpay_order_id": payment_order["id"],
        "amount": payment_order["amount"],
        "key": RAZORPAY_KEY_ID
    }

@app.post("/verify-payment")
def verify_payment(
    data: schemas.PaymentVerify,
    db: Session = Depends(get_db)
):
    try:
        # Verify Razorpay signature
        client.utility.verify_payment_signature({
            "razorpay_order_id": data.razorpay_order_id,
            "razorpay_payment_id": data.razorpay_payment_id,
            "razorpay_signature": data.razorpay_signature
        })

        # Get order
        order = db.query(models.Order).filter(
            models.Order.id == data.local_order_id
        ).first()

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        if order.razorpay_order_id != data.razorpay_order_id:
            raise HTTPException(
                status_code=400,
                detail="Order mismatch"
            )

        # Update payment details
        order.status = "paid"
        order.payment_id = data.razorpay_payment_id
        order.payment_signature = data.razorpay_signature


        # ---------------------------
        # Reduce stock + clear cart
        # ---------------------------
        cart_items = db.query(models.Cart).filter(
            models.Cart.user_id == order.user_id
        ).all()

        for item in cart_items:

            product = db.query(models.Product).filter(
                models.Product.id == item.product_id
            ).first()

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} not found"
                )

            if product.stock < item.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for {product.name}"
                )

            # reduce inventory
            product.stock -= item.quantity

            # remove item from cart
            db.delete(item)


        db.commit()

        return {
            "message": "Payment verified and order placed successfully",
            "order_status": order.status
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
