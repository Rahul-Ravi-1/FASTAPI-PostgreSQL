# Product Management API

A FastAPI-based CRUD API for managing products with PostgreSQL database.

## Features

- **CRUD Operations**: Create, Read, Update, Delete products
- **Pydantic Models**: Data validation and serialization
- **PostgreSQL**: Robust database backend
- **FastAPI**: Modern, fast web framework with automatic API documentation
- **SQLAlchemy**: ORM for database operations

## Project Structure

```
postgre/
├── app/
│   ├── api/              # API endpoints
│   │   └── products.py   # Product API routes
│   ├── database/        # Database configuration
│   │   ├── config.py     # Database connection
│   │   ├── models.py     # SQLAlchemy models
│   │   └── crud.py       # CRUD operations
│   └── models/           # Pydantic models
│       └── product.py    # Product data models
├── main.py              # FastAPI application
├── pyproject.toml       # Project dependencies
└── README.md           # This file
```

## Setup Instructions

### 1. Prerequisites
- Python 3.12+
- PostgreSQL database

### 2. Database Setup
1. Install PostgreSQL
2. Create a database named `postgre_db`
3. Update the `DATABASE_URL` in `app/database/config.py` with your credentials:
   ```python
   DATABASE_URL = "postgresql://username:password@localhost:5432/postgre_db"
   ```

### 3. Install Dependencies
```bash
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies (already done with uv)
uv sync
```

### 4. Run the Application
```bash
python main.py
```

The API will be available at: http://localhost:8000

## API Documentation

- **Interactive Docs**: http://localhost:8000/docs
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Endpoints

### Products
- `POST /products/` - Create a new product
- `GET /products/` - Get all products (with pagination)
- `GET /products/{product_id}` - Get a specific product
- `PUT /products/{product_id}` - Update a product
- `DELETE /products/{product_id}` - Delete a product
- `GET /products/search/?name={name}` - Search products by name

### Other Endpoints
- `GET /` - Root endpoint
- `GET /health` - Health check

## Example Usage

### Create a Product
```bash
curl -X POST "http://localhost:8000/products/" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Laptop",
       "description": "High-performance laptop",
       "price": 999.99,
       "stock_quantity": 10
     }'
```

### Get All Products
```bash
curl -X GET "http://localhost:8000/products/"
```

## Testing with Postman

1. Start the application
2. Download the OpenAPI JSON from http://localhost:8000/openapi.json
3. Import it into Postman
4. Test the CRUD operations

## Dependencies

- FastAPI: Web framework
- Uvicorn: ASGI server
- Pydantic: Data validation
- SQLAlchemy: ORM
- psycopg2-binary: PostgreSQL adapter

