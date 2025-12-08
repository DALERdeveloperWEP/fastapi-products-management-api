from .models import Products
from .db import get_db


def create_product(name: str, category: str, price: float) -> None:
    p = Products(name=name, category=category, price=price)
    
    with get_db() as session:
        session.add(p)
        session.commit()
        session.refresh(p)

def get_all_product():
    with get_db() as session:
        return session.query(Products).all()

def get_product_by_id(id: int):
    with get_db() as session:
        return session.query(Products).get(id)
    
def search_product_by_name(name: str):
    with get_db() as session:
        return session.query(Products).filter(Products.name.ilike(f'%{name}%')).all()

def get_all_phone_products():
    with get_db() as session:
        return session.query(Products).filter(Products.category=='phone').all()
    
def get_all_laptop_products():
    with get_db() as session:
        return session.query(Products).filter(Products.category=='laptop').all()

def get_filter_stock(status):
    with get_db() as session:
        return session.query(Products).filter(Products.in_stock==status).all()
    
def get_filter_category(category_name: str):
    with get_db() as session:
        return session.query(Products).filter(Products.category==category_name).all()
    
def get_filter_price(min_price: float | int, max_price: float | int):
    with get_db() as session:
        return session.query(Products).filter(Products.price >= min_price, Products.price <= max_price).all()

def send_filter_products(limit: int, offset: int):
    with get_db() as session:
        return session.query(Products).limit(limit).offset(offset).all()