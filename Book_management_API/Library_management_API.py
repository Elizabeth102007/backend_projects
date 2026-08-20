from fastapi import FastAPI, status, HTTPException, Depends
from pydantic import BaseModel, Field
from fastapi.security import APIKeyHeader
from dotenv import load_dotenv
import os

load_dotenv()

class BookCreate(BaseModel):
    title : str = Field(min_length= 2, max_length=120)
    author: str= Field(min_length=2, max_length= 100)
    isbn: str = Field(min_length=13, max_length= 13)
    genre: str = Field(min_length=2, max_length= 100)
    publication_year: int = Field(gt=0)
    available: bool = True

class BookUpdate(BaseModel):
    title : str | None = None
    author: str | None = None
    isbn: str | None = None
    genre: str | None = None
    publication_year: int | None = None
    available: bool | None = None

class BookResponse(BaseModel):
    id : int
    title : str = Field(min_length= 2, max_length=120)
    author: str= Field(min_length=2, max_length= 100)
    isbn: str = Field(min_length=13, max_length= 13)
    genre: str = Field(min_length=2, max_length= 100)
    publication_year: int = Field(gt=0)
    available: bool = True

# Store books in a dict: key is integer book_id, value is BookResponse instance
books: dict[int, "BookResponse"] = {}
id_counter = 0  

API_KEY = os.getenv("BOOK_API")
# defines the header scheme so it shows up in Swagger docs
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def validate_api_key(x_api_key: str| None = Depends(api_key_header)):
    if x_api_key != API_KEY:
            raise HTTPException(status_code=401, detail="Invalid API key")

app = FastAPI(dependencies=[Depends(validate_api_key)])

# isbn dulplicate check helper function
def is_isbn_taken(isbn: str, exclude_book_id: int | None = None) -> bool:
    for book_id, book in books.items():
        # Exclude the current book during updates
        if book_id != exclude_book_id and book.isbn == isbn:
            return True
    return False

# routes
@app.post("/books", response_model= BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(bookcreate: BookCreate):

    # Check for duplicate ISBNresponse_model= BookResponse
    if is_isbn_taken(bookcreate.isbn):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Book with ISBN '{bookcreate.isbn}' already exists.",
        )

    global id_counter
    id_counter += 1

    new_book = BookResponse(id=id_counter, **bookcreate.model_dump())
    books[id_counter] = new_book
    return new_book


@app.get("/books", response_model= list[BookResponse], status_code=status.HTTP_200_OK)
async def get_all_books(
    genre: str | None = None,
    available: bool | None = None,  
    author: str | None = None,
):
    # start with all books from the dictionary values
    filtered_books = list(books.values())

    # filter by genre (case-insensitive)
    if genre is not None:
        filtered_books = [
            b for b in filtered_books 
            if b.genre.lower() == genre.lower()
        ]

    # filter by available status
    if available is not None:
        filtered_books = [
            b for b in filtered_books 
            if b.available == available
        ]

    # filter by author (partial match, case-insensitive)
    if author is not None:
        filtered_books = [
            b for b in filtered_books 
            if author.lower() in b.author.lower()
        ]

    return filtered_books

@app.get("/books/{book_id}", response_model= BookResponse, status_code=status.HTTP_200_OK)
async def get_a_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    return books[book_id]


@app.put("/books/{book_id}", response_model= BookResponse, status_code=status.HTTP_200_OK)
async def update_book_put(book_id: int, book_in: BookCreate):
    if book_id not in books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )

    # check for duplicate ISBN, excluding the book's own ID
    if is_isbn_taken(book_in.isbn, exclude_book_id=book_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Book with ISBN '{book_in.isbn}' already exists.",
        )

    updated_book = BookResponse(id=book_id, **book_in.model_dump())
    books[book_id] = updated_book
    return updated_book


@app.patch("/books/{book_id}", response_model= BookResponse, status_code=status.HTTP_200_OK)
async def update_book_patch(book_id: int, book_in: BookUpdate):
    if book_id not in books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )

    # Only run the check if an ISBN was actually provided in the request
    if book_in.isbn is not None:
        if is_isbn_taken(book_in.isbn, exclude_book_id=book_id):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Book with ISBN '{book_in.isbn}' already exists.",
            )

    stored_book_data = books[book_id].model_dump()
    update_data = book_in.model_dump(exclude_unset=True)

    stored_book_data.update(update_data)
    updated_book = BookResponse(**stored_book_data)

    books[book_id] = updated_book
    return updated_book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    del books[book_id]

