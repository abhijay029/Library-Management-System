from fastapi import FastAPI
from dbconnect import LearningDB
from schema import BookRequest, PatchBook
from psycopg2 import sql

app = FastAPI()
db = LearningDB()
curr = db.get_cursor()
conn = db.get_conn()
tb = db.get_table()

@app.get('/')
def home_page():

    return {'message': "Welcome"}

@app.get('/books')
def get_all_books():

    curr.execute(sql.SQL("SELECT * FROM {}").format(sql.Identifier(tb)))
    rows = curr.fetchall()

    return [{'id': row[0], 'name': row[1], 'genre': row[2], 'price': row[3], 'author': row[4]} 
            for row in rows]

@app.get('/books/{id}')
def get_one_book(id: int):

    curr.execute(sql.SQL("SELECT * FROM {} WHERE id = %s").format(sql.Identifier(tb)), 
                 (id,))
    row = curr.fetchone()

    return {'id': row[0], 'name': row[1], 'genre': row[2], 'price': row[3], 'author': row[4]}

@app.post('/books')
def add_book(book: BookRequest):
    
    curr.execute(sql.SQL("INSERT INTO {} (name, genre, price, author) VALUES (%s, %s, %s, %s)").format(sql.Identifier(tb)), 
                 (book.name, book.genre, book.price, book.author))
    conn.commit()

    return {'message': f'Successfully added employee {book.name}'}

@app.put('/books/{id}')
def update_book(book: BookRequest, id: int):

    curr.execute(sql.SQL("UPDATE {} SET name = %s, genre = %s, price = %s, author = %s WHERE id = %s").format(sql.Identifier(tb)), 
                 (book.name, book.genre, book.price, book.author, id))
    conn.commit()

    return {'message': f"Updated Employee with ID {id}"}

@app.patch('/books/{id}')
def patch_book(book: PatchBook, id: int):
    message = "Edited:"

    if book.name != None:
        curr.execute(sql.SQL("UPDATE {} SET name = %s WHERE id = %s").format(sql.Identifier(tb)), 
                 (book.name, id))
        conn.commit()
        message += f"\nname -> {book.name}" 

    if book.genre != None:
        curr.execute(sql.SQL("UPDATE {} SET genre = %s WHERE id = %s").format(sql.Identifier(tb)), 
                 (book.genre, id))
        conn.commit()
        message += f"\ngenre -> {book.genre}"

    if book.price != None:
        curr.execute(sql.SQL("UPDATE {} SET price = %s WHERE id = %s").format(sql.Identifier(tb)), 
                 (book.price, id))
        conn.commit()
        message += f"\nrole -> {book.price}"
    
    return {'message': message}

@app.delete('/books/{id}')
def delete_one_book(id: int):

    curr.execute(sql.SQL("DELETE FROM {} WHERE id = %s").format(sql.Identifier(tb)), 
                 (id,))
    conn.commit()

    return {"message": f"Deleted record with id = {id}"}

@app.delete('/employees')
def delete_all_books():

    curr.execute(sql.SQL("TRUNCATE TABLE {}").format(sql.Identifier(tb)))
    conn.commit()

    return {"message": "All records DELETED"}