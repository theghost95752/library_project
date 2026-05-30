from app import app
from models import db, Book, Members, Borrow
from faker import Faker
from random import choice, random

fake = Faker()

with app.app_context():
    Book.query.delete()
    Members.query.delete()
    Borrow.query.delete()

    print("Cleared tables")

    books = []
    for i in range(15):
        book = Book(name = fake.name(), author = fake.name(), published_year = fake.year())
        books.append(book)

    db.session.add_all(books)
    db.session.commit()
    print("Books added")

    members = []
    for i in range(15):
        member = Members(name = fake.name(), email = fake.email())
        members.append(member)

    db.session.add_all(members)
    db.session.commit()
    print("Members added")

    borrows = []
    for i in range(20):
        borrow = Borrow(member_id = choice(members).id, book_id = choice(books).id, borrowed_at = fake.date(), returned_at = fake.date())
        borrows.append(borrow)

    db.session.add_all(borrows)
    db.session.commit()
    print("Borrowing system updated")

