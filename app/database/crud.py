from sqlalchemy.orm import Session
from typing import List, Optional
from app.database.models import ProductDB
from app.models.product import ProductCreate, ProductUpdate


class ProductCRUD:
    """CRUD operations for Product model"""

    @staticmethod
    def create_product(db: Session, product: ProductCreate) -> ProductDB:
        """Create a new product"""
        db_product = ProductDB(
            name=product.name,
            description=product.description,
            price=product.price,
            stock_quantity=product.stock_quantity
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def get_product(db: Session, product_id: int) -> Optional[ProductDB]:
        """Get a product by ID"""
        return db.query(ProductDB).filter(ProductDB.id == product_id).first()

    @staticmethod
    def get_products(db: Session, skip: int = 0, limit: int = 100) -> List[ProductDB]:
        """Get all products with pagination"""
        return db.query(ProductDB).offset(skip).limit(limit).all()

    @staticmethod
    def update_product(db: Session, product_id: int, product_update: ProductUpdate) -> Optional[ProductDB]:
        """Update a product"""
        db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
        if not db_product:
            return None

        update_data = product_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_product, field, value)

        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int) -> bool:
        """Delete a product"""
        db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
        if not db_product:
            return False

        db.delete(db_product)
        db.commit()
        return True

    @staticmethod
    def search_products(db: Session, name: str) -> List[ProductDB]:
        """Search products by name"""
        return db.query(ProductDB).filter(ProductDB.name.ilike(f"%{name}%")).all()

