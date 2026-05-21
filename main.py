from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}

@app.get("/products")
def get_products():
    return ["Laptop", "Mouse", "Keyboard"]

@app.post("/products")
def create_product():
    return {"message": "Produk berhasil ditambahkan"}

# @app.get("/products/{product_id}")
# def get_product(product_id: int):
#     return {"product_id": product_id}

@app.get("/products")
def get_products(category: str):
    return {"category": category}


@app.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id != 1:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {"product_id": product_id}

class User(BaseModel):
    name: str
    email: str
    age: int

@app.post("/register")
def register(user: User):
    return user