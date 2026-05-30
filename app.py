import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_migrate import Migrate 
from models import db, Book, Members, Borrow

# initialize app
app = Flask(__name__) 

load_dotenv()

# config
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
app.config['SQLALCHEMY_TRACK_MODIFICATION'] = False

# initializing API
db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def home():
    return "Welcome to the library"

#------BOOKS-------
#----get books-----
@app.route('/books', methods = ['GET'])
def get_books():
    books = Book.query.all()

    return jsonify([
        {"id": book.id,"name": book.name, "author": book.author, "published_year": book.published_year, "available": book.available }
        for book in books
    ])

# ---- create book--------
@app.route('/books', methods = ['POST'])
def create_book():
    data = request.get_json()

    if not data["name"] or not data["author"] or not data["published_year"]:
        return jsonify({"Error": "Ensure all fields are filled"}), 404

    new_book = Book(
        name = data["name"],
        author = data["author"],
        published_year = data["published_year"],
        available = data["available"]
    )

    db.session.add(new_book)
    db.session.commit()

    return jsonify({"message": "book created successfully"}), 201

#---- get book by id ---------
@app.route('/books/<int:id>', methods = ['GET'])
def get_books_by_id(id):
    book = Book.query.get(id)

    if not Book:
        return jsonify({"error": "Book not found."}), 404

    return jsonify({
        "id": book.id,
        "name": book.name,
        "author": book.author,
        "published_year": book.published_year,
        "available": book.available
    }), 200

#-----MEMBERS-----
#----get members---
@app.route('/members', methods = ['GET'])
def get_members():
    members = Members.query.all()

    return jsonify([
        {"id": member.id,"name": member.name, "email": member.email}
        for member in members
    ])

#------create members-------
@app.route('/members', methods = ['POST'])
def create_member():
    data = request.get_json()

    if not data["name"] or not data["email"]:
        return jsonify({"Error": "Ensure all fields are filled"}), 404

    new_member = Members(
        name = data["name"],
        email = data["email"]
    )

    db.session.add(new_member)
    db.session.commit()

    return jsonify({"message": "Member created successfully"}), 201

#------BORROW-------
#----get borrowed books----
@app.route('/borrows', methods = ['GET'])
def get_borrows():
    borrows = Borrow.query.all()

    return jsonify([
        {"id": borrow.id,
        "member_id": borrow.member.id,
        "book_id": borrow.book.id,
        "borrowed_at": borrow.borrowed_at,
        "returned_at": borrow.returned_at
        }
       
        for borrow in borrows
    ])
#----add borrowed books----
@app.route('/borrows', methods = ['POST'])
def create_borrows():
    data = request.get_json()

    if not data["member_id"] or not data["book_id"] or not data["borrowed_at"] or not data["returned_at"]:
        return jsonify({"Error": "Ensure all fields are filled"}), 404

    new_borrow = Borrow(
        member_id = data["member_id"],
        book_id = data["book_id"],
        borrowed_at = data["borrowed_at"],
        returned_at = data["returned_at"]
    )

    db.session.add(new_borrow)
    db.session.commit()

    return jsonify({"message": "Borrow created successfully"}), 201

#-----delete books------
@app.route('/books/<int:id>', methods = ['DELETE'])
def delete_book(id):
    book = Book.query.get(id)

    if not book:
        return jsonify({"error": "Book not found"}), 404
    
    db.session.delete(book)
    db.session.commit()

    return jsonify({"message": "Book deleted successfully"}), 200

#-----delete members------
@app.route('/members/<int:id>', methods = ['DELETE'])
def delete_members(id):
    member = Members.query.get(id)
    
    if not member:
        return jsonify({"error": "Member not found"})
    
    db.session.delete(member)
    db.session.commit()

    return jsonify({"message": "Member deleted successfully"}), 200

#------delete borrow--------
@app.route('/borrows/<int:id>', methods = ['DELETE'])
def delete_borrows(id):
    borrow = Borrow.query.get(id)

    if not borrow:
        return jsonify({"error": "Borrow not found"}), 404
    
    db.session.delete(borrow)
    db.session.commit()

    return jsonify({"message": "Borrow deleted successfully"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=8000)
