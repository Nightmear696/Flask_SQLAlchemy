from flask import request, jsonify
from src.config import db
from src.models.book import Book

def init_api_routes(app):

    @app.route('/api/book', methods=['POST'])
    def create_book():
        data = request.get_json() # Recogemos datos del body
        
        # Creamos el objeto Python
        new_book = Book(
            title=data.get('title'),
            author=data.get('author'),
            pages=data.get('pages')
        )
        
        # Añadimos y confirmamos en BBDD
        db.session.add(new_book)
        db.session.commit()
        
        return jsonify({
            'id': new_book.id,
            'title': new_book.title,
            'message': 'Libro creado correctamente'
        }), 201

    @app.route('/api/books', methods=['GET'])
    def get_books():
        books = db.session.query(Book).all() # Consultar todos
        result = []
        for book in books:
            result.append({
                'id': book.id,
                'title': book.title,
                'author': book.author,
                'pages': book.pages
            })
        return jsonify(result)

    @app.route('/api/book/<int:book_id>', methods=['GET'])
    def get_book_by_id(book_id):
        book = db.session.query(Book).get(book_id) # Buscar por ID
        
        if book is None:
            return jsonify({"error": "Libro no encontrado"}), 404
        
        return jsonify({
            'id': book.id,
            'title': book.title,
            'author': book.author,
            'pages': book.pages
        })

    @app.route('/api/book/<int:book_id>', methods=['PUT'])
    def update_book(book_id):
        book_data = request.get_json()
        book_bd = db.session.query(Book).get(book_id)

        if book_bd is None:
            return jsonify({"error": "Libro no encontrado"}), 404
        
        # Actualizamos los campos si existen en el JSON
        book_bd.title = book_data.get("title", book_bd.title)
        book_bd.author = book_data.get("author", book_bd.author)
        book_bd.pages = book_data.get("pages", book_bd.pages)
        
        db.session.commit() # Guardamos cambios
        
        return jsonify({
            'id': book_bd.id,
            'title': book_bd.title,
            'author': book_bd.author,
            'pages': book_bd.pages,
            'message': 'Libro actualizado'
        }), 200

    @app.route('/api/book/<int:book_id>', methods=['DELETE'])
    def delete_book(book_id):
        book = db.session.query(Book).get(book_id)
        
        if book is None:
            return "Libro no encontrado", 404
        
        db.session.delete(book) # Borramos objeto
        db.session.commit()
        
        return jsonify({'message': 'Libro eliminado'}), 204