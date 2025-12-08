from src.models import *
from src.db import get_db, Base, engine
from src.models import Products
from src.crud import (
    create_product, get_all_product, 
    get_product_by_id, search_product_by_name
)
from src.fastapi import app

# create_product('redmi note 10 pro', 'phone', 4312000.00)
# create_product('redmi note 8', 'phone', 3112000.00)
# create_product('Macbook air m2', 'laptop', 10112000.00)

# for product in get_all_product():
#     print(product)

# for product in search_product_by_name('ma'):
#     print(product)

# print(get_product_by_id(1))

# create_product("redmi note 10 pro", "phone", 4312000)
# create_product("redmi note 8", "phone", 3112000)
# create_product("Macbook air m2", "laptop", 10112000)
# create_product("iPhone 13", "phone", 799)
# create_product("Samsung S22", "phone", 699)
# create_product("MacBook Air", "laptop", 999)
# create_product("Xiaomi Redmi Note", "phone", 299)
# create_product("Dell XPS 13", "laptop", 1299)











Base.metadata.create_all(engine)