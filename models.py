from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Book(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(200), nullable = False)
    author = db.Column(db.String(200), nullable = False)
    published_year = db.Column(db.Integer)
    available = db.Column(db.Boolean, default = True)

    borrows = db.relationship("Borrow", back_populates = "book", cascade="all, delete")


class Members(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(200), nullable = False)
    email = db.Column(db.String(200), nullable = False, unique = True)

    borrows = db.relationship("Borrow", back_populates = "member", cascade="all, delete")

class Borrow(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable = False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable = False)
    borrowed_at = db.Column(db.DateTime, nullable = False)
    returned_at = db.Column(db.DateTime, nullable = False)

    book = db.relationship("Book", back_populates = "borrows", cascade="all, delete")
    member = db.relationship("Members", back_populates = "borrows", cascade="all, delete")

