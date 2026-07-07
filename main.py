from fastapi import FastAPI

app = FastAPI()
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    }
]

@app.get("/books/statistics")
def get_books_statistics():
    total_books = len(books)
    
    available_books = sum(1 for book in books if book.get("is_available") == True)
    borrowed_books = sum(1 for book in books if book.get("is_available") == False)
    
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }
    
@app.get("/books/categories")
def get_books_categories():
    unique_categories = list(set(book["category"] for book in books if "category" in book))
    return {
        "categories": unique_categories
    }
    
@app.get("/books/latest")
def get_books_latest():
    if not books:
        return {"message": "No books available"}
    latest_book = books[0]
    for book in books:
        if book.get("year", 0) > latest_book.get("year", 0):
            latest_book = book
    return latest_book