from sqlalchemy import ForeignKey, Column, String, Integer, Boolean, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime


class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(50))
    last_name = Column(String(20))
    first_name = Column(String(20))
    email = Column(String(100))
    created_at = Column(DateTime, default=datetime.now)
    is_active = Column(Boolean, default=True)
    password = Column(String())

    comments = relationship('Comments', back_populates='author')
    code_verifications = relationship('CodeVerify', back_populates='user')
    orders = relationship('Orders', back_populates='user')


class CodeVerify(Base):
    __tablename__ = 'code_verify'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    code = Column(String(50))
    is_active = Column(Boolean, default=True)
    expiration_time = Column(DateTime)
    created_at = Column(DateTime, default=datetime.now)

    user = relationship('Users', back_populates='code_verifications')