# products/models.py
from sqlalchemy import ForeignKey, Column, String, Integer, Numeric, Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime


class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(20))
    created_at = Column(DateTime, default=datetime.now)

    products = relationship('Products', back_populates='category')


class Products(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    title = Column(String(20))
    desc = Column(Text, nullable=False)
    price = Column(Numeric(10, 2))
    category_id = Column(Integer, ForeignKey('categories.id'))
    created_at = Column(DateTime, default=datetime.now)

    category = relationship('Category', back_populates='products')
    comments = relationship('Comments', back_populates='product')
    orders = relationship('Orders', back_populates='product')


class Comments(Base):
    __tablename__ = 'comments'

    id = Column(Integer, primary_key=True)
    text = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    products_id = Column(Integer, ForeignKey('products.id'))
    user_id = Column(Integer, ForeignKey('users.id'))

    author = relationship('Users', back_populates='comments')
    product = relationship('Products', back_populates='comments')


class Orders(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey('products.id'))
    user_id = Column(Integer, ForeignKey('users.id'))
    count = Column(Integer, nullable=False, default=1)

    product = relationship('Products', back_populates='orders')
    user = relationship('Users', back_populates='orders')