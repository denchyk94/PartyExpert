from app.models import Category, Product
from app.schemas import CategoryOut, ProductOut


def category_to_out(category: Category) -> CategoryOut:
    return CategoryOut(
        id=category.id,
        slug=category.slug,
        name=category.names(),
        image_url=category.image_url,
    )


def product_to_out(product: Product) -> ProductOut:
    return ProductOut(
        id=product.id,
        slug=product.slug,
        category_id=product.category_id,
        category_slug=product.category.slug,
        name=product.names(),
        description=product.descriptions(),
        price=product.price,
        currency=product.currency,
        image_url=product.image_url,
        stock=product.stock,
    )
