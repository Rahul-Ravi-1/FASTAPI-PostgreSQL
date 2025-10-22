# FastAPI + PostgreSQL CRUD Application - Learning Guide

## 🎯 What We Built
A complete web API for managing products with PostgreSQL database.

## 📁 Project Structure Explained

```
postgre/
├── app/
│   ├── models/product.py      # Data validation (Pydantic models)
│   ├── database/
│   │   ├── config.py         # Database connection settings
│   │   ├── models.py         # Database table structure (SQLAlchemy)
│   │   └── crud.py           # Database operations (Create, Read, Update, Delete)
│   └── api/products.py       # API endpoints (URLs users can visit)
├── main.py                   # Application entry point
└── pyproject.toml            # Dependencies and project info
```

## 🔧 How Each Part Works

### 1. Models (`app/models/product.py`)
**Purpose**: Define what a product looks like and validation rules
```python
class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)  # Must be positive
    stock_quantity: int = Field(..., ge=0)  # Must be 0 or more
```
**Think of it as**: A contract that says "a product must have a name, price, and stock quantity"

### 2. Database Models (`app/database/models.py`)
**Purpose**: Create the actual database table
```python
class ProductDB(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
```
**Think of it as**: Creating a spreadsheet with columns

### 3. CRUD Operations (`app/database/crud.py`)
**Purpose**: How to interact with the database
- `create_product()` - Add new product
- `get_product()` - Find product by ID
- `update_product()` - Change product details
- `delete_product()` - Remove product

### 4. API Endpoints (`app/api/products.py`)
**Purpose**: URLs that users can visit
- `POST /products/` - Create a new product
- `GET /products/` - Get all products
- `GET /products/{id}` - Get specific product
- `PUT /products/{id}` - Update product
- `DELETE /products/{id}` - Delete product

## 🚀 How to Run the Application

1. **Activate virtual environment**:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. **Start the application**:
   ```powershell
   python main.py
   ```

3. **Access the API**:
   - Main API: http://localhost:8000/
   - Interactive docs: http://localhost:8000/docs
   - OpenAPI JSON: http://localhost:8000/openapi.json

## 🧪 How to Test the API

### Using the Interactive Docs (Easiest):
1. Go to http://localhost:8000/docs
2. Click "Try it out" on any endpoint
3. Fill in the data and click "Execute"

### Using curl commands:
```bash
# Get all products
curl http://localhost:8000/products/

# Create a new product
curl -X POST "http://localhost:8000/products/" \
     -H "Content-Type: application/json" \
     -d '{"name": "Laptop", "price": 999.99, "stock_quantity": 10}'
```

## 🔍 Key Concepts You Should Understand

### 1. **Virtual Environments**
- Isolates your project dependencies
- Prevents conflicts between different projects
- Always activate before running: `.\.venv\Scripts\Activate.ps1`

### 2. **Dependencies**
- `fastapi` - Web framework for building APIs
- `uvicorn` - Server to run FastAPI apps
- `pydantic` - Data validation
- `sqlalchemy` - Database ORM
- `psycopg2-binary` - PostgreSQL adapter

### 3. **Database Connection**
- Uses PostgreSQL with connection string: `postgresql://postgres:6811@localhost:5432/postgres`
- SQLAlchemy creates tables automatically
- CRUD operations handle all database interactions

### 4. **API Design**
- RESTful endpoints (GET, POST, PUT, DELETE)
- Automatic validation with Pydantic
- Automatic documentation with FastAPI
- Error handling with HTTP status codes

## 🎓 Next Learning Steps

### Beginner Level:
1. **Modify the Product model** - Add a new field like `category`
2. **Change validation rules** - Make price optional
3. **Add a new endpoint** - Get products by category
4. **Test with the interactive docs**

### Intermediate Level:
1. **Add authentication** - User login/logout
2. **Add more models** - Categories, Users, Orders
3. **Add file uploads** - Product images
4. **Add search functionality**

### Advanced Level:
1. **Add caching** - Redis for performance
2. **Add background tasks** - Email notifications
3. **Add testing** - Unit and integration tests
4. **Deploy to cloud** - AWS, Heroku, or DigitalOcean

## 🐛 Common Issues and Solutions

### Port Already in Use:
```bash
# Kill the process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

### Database Connection Issues:
- Check if PostgreSQL is running
- Verify password in `app/database/config.py`
- Check connection string

### Import Errors:
- Make sure virtual environment is activated
- Check if all dependencies are installed: `uv sync`

## 📚 Resources for Deeper Learning

- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **SQLAlchemy Tutorial**: https://docs.sqlalchemy.org/en/20/tutorial/
- **PostgreSQL Documentation**: https://www.postgresql.org/docs/
- **Pydantic Documentation**: https://docs.pydantic.dev/

## 🎯 Real-World Applications

This exact pattern is used in:
- E-commerce platforms (Shopify, Amazon)
- Content management systems (WordPress)
- Social media APIs (Twitter, Instagram)
- Any application that stores and manages data

## 💡 Key Takeaways

1. **Separation of Concerns**: Models, Database, API are separate
2. **Data Validation**: Pydantic ensures data integrity
3. **Database Abstraction**: SQLAlchemy handles database complexity
4. **Automatic Documentation**: FastAPI generates API docs
5. **Modern Python**: Uses latest tools and best practices

Remember: The best way to learn is to **break things and fix them**! Try modifying the code and see what happens.
