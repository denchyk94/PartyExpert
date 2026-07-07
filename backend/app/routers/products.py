from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Category, Product
from app.schemas import ProductOut
from app.serializers import product_to_out

router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("", response_model=list[ProductOut])
def list_products(
    category: str | None = Query(default=None, description="Category slug filter"),
    search: str | None = Query(default=None, description="Search term (matches any language)"),
    db: Session = Depends(get_db),
):
    query = db.query(Product).options(joinedload(Product.category)).filter(Product.is_active.is_(True))

    if category:
        query = query.join(Category).filter(Category.slug == category)

    if search:
        term = f"%{search.lower()}%"
        query = query.filter(
            Product.name_en.ilike(term)
            | Product.name_sk.ilike(term)
            | Product.name_es.ilike(term)
            | Product.name_uk.ilike(term)
        )

    products = query.order_by(Product.name_en).all()
    return [product_to_out(p) for p in products]


@router.get("/{slug}", response_model=ProductOut)
def get_product(slug: str, db: Session = Depends(get_db)):
    product = (
        db.query(Product)
        .options(joinedload(Product.category))
        .filter(Product.slug == slug)
        .first()
    )
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product_to_out(product)
