from sqlalchemy import ForeignKey, Column, String, Integer, Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime
from users.models import Users


class Post(Base):
    __tablename__ = 'post'

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    content = Column(Text)
    image = Column(String(255))
    view_count = Column(Integer, default=0)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    user_id = Column(Integer, ForeignKey('users.id'))

    author = relationship('Users', back_populates='posts')
    comments = relationship('Comments', back_populates='post')



class Comments(Base):
    __tablename__ = 'comments'

    id = Column(Integer, primary_key=True)
    text = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    post_id = Column(Integer, ForeignKey('post.id'))
    user_id = Column(Integer, ForeignKey('users.id'))

    author = relationship('Users', back_populates='comments')
    post = relationship('Post', back_populates='comments')