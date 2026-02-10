# Database models user
from werkzeug.security import check_password_hash
from datetime import datetime
from app import db


class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    email=db.Column(db.String(120),nullable=False,unique=True)
    password_hash=db.Column(db.String(100),nullable=False)
    username=db.Column(db.String(100))
    created_at=db.Column(db.DateTime,default=datetime.utcnow)
    updated_at=db.Column(db.DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    #Relationship defined
    tasks=db.relationship('Task',backref='user',lazy=True)
    categories=db.relationship('Category',backref='user',lazy=True)
    
    #Avoid to crash the code
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

