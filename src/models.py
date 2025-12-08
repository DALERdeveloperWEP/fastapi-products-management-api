from .db import Base
from sqlalchemy import Column, Integer, String, DATE, Float, ForeignKey, Boolean, text

class Products(Base):
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(length=150), nullable=False)
    category = Column(String(length=50), nullable=False)
    price = Column(Float, nullable=False)
    in_stock = Column(Boolean, default=True, server_default=text('true'))
    
    
    @property
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "category": self.category,
            "in_stock": self.in_stock
        }

    def __repr__(self):
        return str(self.to_dict)
