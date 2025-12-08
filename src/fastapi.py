from fastapi import FastAPI, Path, Query
from src.crud import (
    create_product, get_all_product, 
    get_product_by_id, search_product_by_name,
    get_all_phone_products, get_all_laptop_products,
    get_filter_stock, get_filter_category,
    get_filter_price, send_filter_products
)

app = FastAPI()


@app.get("/")
def home():
    return get_all_product()

@app.get("/products/")
def all_products():
    return get_all_product()

@app.get("/products/search")
def search_name(name: str):
    return search_product_by_name(name)

@app.get("/products/filter/category")
def category_products(category: str):
    p = get_filter_category(category)
    if p:
        return p
    else:
        return {404: "Not Found"}

@app.get("/products/filter/price")
def filter_price(min_price: int | float = 1, max_price: int | float = 9999):
    return get_filter_price(min_price, max_price)

@app.get("/products/paginated")
def paginated_products(limit: int = 10, offset: int = 0):
    return send_filter_products(limit, offset)

@app.get("/products/{product_id}/")
def get_product_id(product_id: int = Path(ge=1, le=9999)):
    product = get_product_by_id(product_id)
    if product:
        return product
    else:
        return {404: "Not Found"}

@app.get("/category/phone/")
def send_catogery_phone():
    return get_all_phone_products()

@app.get("/category/laptop/")
def send_category_laptop():
    return get_all_laptop_products()

@app.get("/products/in-stock")
def is_stock_products(status: bool):
    return get_filter_stock(status)

