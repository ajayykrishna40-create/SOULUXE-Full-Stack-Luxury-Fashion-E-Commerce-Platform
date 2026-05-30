from pydantic import BaseModel

# -------- USER --------
class UserCreate(BaseModel):
    name: str
    email: str
    password: str



class CategoryCreate(BaseModel):
    name: str
# -------- PRODUCT --------
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    stock: int
    category_id: int
    image_url: str
# -------- CART --------
class CartCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int

class UserLogin(BaseModel):
    email: str
    password: str

class PaymentVerify(BaseModel):
    local_order_id: int
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str