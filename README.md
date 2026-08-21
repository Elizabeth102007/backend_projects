
# Student API

This is a simple REST API built with **FastAPI** and **Pydantic** for managing student records. The API allows clients to create students, retrieve all students, and retrieve an individual student by ID.

The project uses an **in-memory Python list** as its data store, making it a focused exercise for learning the fundamentals of FastAPI, API endpoints, request bodies, path parameters, Pydantic validation, and HTTP error handling.

## How It Works

* Student data is validated using Pydantic models
* New students are created through a `POST` request
* Each student is automatically assigned an ID
* All students can be retrieved through a `GET` request
* Individual students can be retrieved using their ID
* Invalid student IDs return a `404 Not Found` response
* Student names and grades have validation constraints
* Data is stored temporarily in memory while the application is running

## Features

* Create a new student
* View all students
* View an individual student by ID
* Automatic student ID generation
* Request body validation with Pydantic
* Grade validation from `0` to `100`
* Student name length validation
* HTTP error handling
* Interactive API documentation through FastAPI

## API Endpoints

| Method | Endpoint                 | Description                 |
| ------ | ------------------------ | --------------------------- |
| `POST` | `/students`              | Create a new student        |
| `GET`  | `/students`              | Retrieve all students       |
| `GET`  | `/students/{student_id}` | Retrieve a specific student |

### Create Student

```http
POST /students
```

Example request body:

```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "grade": 85
}
```

The API validates the data, creates the student, assigns an ID, and returns the newly created student.

### Get All Students

```http
GET /students
```

Returns all students currently stored in memory.

### Get Student By ID

```http
GET /students/{student_id}
```

For example:

```http
GET /students/1
```

If the student does not exist, the API returns a `404 Not Found` response.

```json
{
    "detail": "Student not found"
}
```

## Data Validation

The `Student` and `StudentCreate` Pydantic models validate student data.

### Name

* Minimum length: `2` characters
* Maximum length: `100` characters

### Grade

* Minimum: `0`
* Maximum: `100`

This prevents invalid grades outside the `0–100` range from being accepted.

## How To Run

Install FastAPI with its standard dependencies:

```bash
pip install "fastapi[standard]"
```

Start the development server using the **FastAPI CLI**:

```bash
fastapi dev main.py
```

Replace `main.py` with the name of your Python file if it is different.

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI also provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

You can use the `/docs` interface to send requests and test each endpoint directly from your browser.

## Example Concepts Demonstrated

* `FastAPI()` creates the API application
* `BaseModel` defines Pydantic data models
* `Field()` adds validation constraints
* `@app.post()` creates a POST endpoint
* `@app.get()` creates GET endpoints
* Path parameters are used with `/students/{student_id}`
* `HTTPException` handles resources that cannot be found
* Python lists provide temporary in-memory storage
* Separate Pydantic models can be used for creating and returning resources
* `async def` is used to define asynchronous API endpoints

## Topics Covered

* FastAPI
* REST APIs
* HTTP Methods
* API Endpoints
* Request Bodies
* Path Parameters
* Pydantic Models
* Data Validation
* `BaseModel`
* `Field`
* HTTP Status Codes
* `HTTPException`
* CRUD Fundamentals
* In-Memory Data Storage
* FastAPI CLI
* Interactive API Documentation
* Asynchronous Python Functions

## Future Improvements

* Add student updates with `PUT`
* Add partial updates with `PATCH`
* Add student deletion with `DELETE`
* Use appropriate HTTP status codes for resource creation and deletion
* Replace in-memory storage with SQLite or PostgreSQL
* Add email validation
* Prevent duplicate students
* Add API authentication
* Organize endpoints using `APIRouter`
* Add automated API tests
* Add persistent database storage


# Product API

This is a simple REST API built with FastAPI and Pydantic for managing products. The API allows clients to create products, retrieve all products, retrieve an individual product by ID, and delete products.

The project uses an **in-memory dictionary** as its data store, making it a focused exercise for learning FastAPI response models, HTTP status codes, path parameters, Pydantic model inheritance, and basic CRUD operations.

## How It Works

* Product data is validated using a Pydantic model
* New products are created through a `POST` request
* Each product is automatically assigned an ID
* Products are stored in an in-memory dictionary
* All products can be retrieved through a `GET` request
* Individual products can be retrieved using their ID
* Products can be deleted using their ID
* Requests for non-existent products return a `404 Not Found` response
* The API returns a `201 Created` status when a product is successfully created
* FastAPI response models control the structure of returned data

## Features

* Create new products
* View all products
* View an individual product by ID
* Delete products
* Automatic product ID generation
* Pydantic request validation
* Pydantic response models
* Response model inheritance
* HTTP status code handling
* `404 Not Found` error handling
* Interactive API documentation through FastAPI

## API Endpoints

| Method   | Endpoint                 | Description                 |
| -------- | ------------------------ | --------------------------- |
| `POST`   | `/products`              | Create a new product        |
| `GET`    | `/products`              | Retrieve all products       |
| `GET`    | `/products/{product_id}` | Retrieve a specific product |
| `DELETE` | `/products/{product_id}` | Delete a product            |

### Create Product

```http
POST /products
```

Example request body:

```json
{
    "name": "Laptop",
    "price": 850.00
}
```

A successful request returns a `201 Created` response containing the newly created product:

```json
{
    "id": 1,
    "name": "Laptop",
    "price": 850.00
}
```

### Get All Products

```http
GET /products
```

Returns a list of all products currently stored in memory.

### Get Product By ID

```http
GET /products/{product_id}
```

For example:

```http
GET /products/1
```

If the product exists, its details are returned.

If the product does not exist, the API returns:

```json
{
    "detail": "Product not found"
}
```

with a `404 Not Found` status code.

### Delete Product

```http
DELETE /products/{product_id}
```

For example:

```http
DELETE /products/1
```

If the product exists, it is removed from the in-memory dictionary and the API returns:

```json
{
    "message": "Product deleted"
}
```

If the product does not exist, a `404 Not Found` error is returned.

## Pydantic Models

The project uses two Pydantic models.

### ProductCreate

Defines the data required when creating a product:

* `name`
* `price`

### ProductResponse

Extends `ProductCreate` and adds:

* `id`

This separates the data the client **sends** when creating a product from the complete data the API **returns**.

## HTTP Status Codes

The API demonstrates explicit HTTP status code handling.

* **201 Created** — product was successfully created
* **404 Not Found** — requested product does not exist
* **200 OK** — successful retrieval or deletion

The `POST /products` endpoint explicitly uses `201 Created` instead of FastAPI's default `200 OK`.

## How To Run

Install FastAPI with its standard dependencies:

```bash
pip install "fastapi[standard]"
```

Start the development server using the FastAPI CLI:

```bash
fastapi dev main.py
```

Replace `main.py` with the name of your Python file if it is different.

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

The `/docs` interface can be used to send requests and test each endpoint directly from the browser.

## Example Concepts Demonstrated

* `FastAPI()` creates the API application
* `BaseModel` defines Pydantic models
* Model inheritance is used with `ProductResponse`
* `model_dump()` converts the Pydantic model into a dictionary
* `response_model` defines the structure of API responses
* `status_code` explicitly defines the response status
* `@app.post()` creates a POST endpoint
* `@app.get()` creates GET endpoints
* `@app.delete()` creates a DELETE endpoint
* Path parameters are used with `/products/{product_id}`
* `HTTPException` handles missing resources
* A Python dictionary provides temporary in-memory storage
* `dict.get()` retrieves products safely
* `dict.pop()` removes products from storage

## Topics Covered

* FastAPI
* REST APIs
* HTTP Methods
* API Endpoints
* Request Bodies
* Path Parameters
* Pydantic Models
* Pydantic Model Inheritance
* Response Models
* `model_dump()`
* HTTP Status Codes
* `HTTPException`
* CRUD Operations
* In-Memory Data Storage
* FastAPI CLI
* Interactive API Documentation

## Future Improvements

* Add product updates with `PUT`
* Add partial updates with `PATCH`
* Add product validation such as minimum and maximum prices
* Replace the in-memory dictionary with SQLite or PostgreSQL
* Add product categories and descriptions
* Prevent duplicate products
* Add authentication and authorization
* Separate endpoints into `APIRouter` modules
* Add automated API tests
* Add database persistence

# Mini App

An illustration example from fastapi tutorial 

