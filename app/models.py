from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)  
    tokens = relationship("TokenTable", back_populates="user")



class TokenTable(Base):
    __tablename__ = "token"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    access_token = Column(String, nullable=False)
    refresh_token = Column(String, nullable=False)
    revoked = Column(Boolean, default=False)
    created_date = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="tokens")



# class Product:
#     __tablename__ = "products"
#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, nullable=False)
#     description = Column(String, nullable=True)
#     price = Column(Integer, nullable=False)
#     stock = Column(Integer, nullable=False)
#     created_date = Column(DateTime, default=datetime.utcnow)
#     updated_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# class Order:
#     __tablename__ = "orders"
#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
#     total_amount = Column(Integer, nullable=False)
#     status = Column(String, default="pending")
#     created_date = Column(DateTime, default=datetime.utcnow)
#     updated_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
#     user = relationship("User")

# class OrderItem:
#     __tablename__ = "order_items"
#     id = Column(Integer, primary_key=True, index=True)
#     order_id = Column(Integer, ForeignKey("orders.id", ondelete="CASCADE"))
#     product_id = Column(Integer, ForeignKey("products.id", ondelete="CASCADE"))
#     quantity = Column(Integer, nullable=False)
#     price = Column(Integer, nullable=False)
#     order = relationship("Order", back_populates="items")
#     product = relationship("Product")
# Order.items = relationship("OrderItem", back_populates="order")

# class Cart:
#     __tablename__ = "carts"
#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
#     created_date = Column(DateTime, default=datetime.utcnow)
#     updated_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
#     user = relationship("User")
#     items = relationship("CartItem", back_populates="cart") 


